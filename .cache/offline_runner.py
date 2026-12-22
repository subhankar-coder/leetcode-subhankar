"""LeetCode Tools offline judge runner. 由系统 Python 运行，超时会被 kill。"""
import sys, os, json, io, contextlib, traceback, time, threading, re, ast


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors else []


def _build_list(arr):
    if not arr:
        return None
    nodes = [ListNode(v) for v in arr]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    return nodes[0]


def _build_tree(arr):
    if not arr or arr[0] is None:
        return None
    root = TreeNode(arr[0])
    q = [root]
    i = 1
    while q and i < len(arr):
        node = q.pop(0)
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            q.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            q.append(node.right)
        i += 1
    return root


def _build_graph(adj_list):
    if not adj_list:
        return None
    nodes = [Node(i + 1) for i in range(len(adj_list))]
    for i, nbrs in enumerate(adj_list):
        nodes[i].neighbors = [nodes[n - 1] for n in nbrs]
    return nodes[0] if nodes else None


def _from_json(val, ptype):
    if val is None:
        return None
    ptype = (ptype or '').lower()
    is_arr = ptype.endswith('[]')
    base = ptype[:-2] if is_arr else ptype
    if 'listnode' in base:
        return [_build_list(v) for v in val] if is_arr else _build_list(val)
    if 'treenode' in base:
        return [_build_tree(v) for v in val] if is_arr else _build_tree(val)
    if base == 'node' or 'graph' in base:
        return [_build_graph(v) for v in val] if is_arr else _build_graph(val)
    return val


def _to_json(val):
    if val is None:
        return []
    if isinstance(val, ListNode):
        result = []
        cur = val
        while cur:
            result.append(cur.val)
            cur = cur.next
        return result
    if isinstance(val, TreeNode):
        if val is None:
            return None
        result = []
        q = [val]
        while q:
            node = q.pop(0)
            if node:
                result.append(node.val)
                q.append(node.left)
                q.append(node.right)
            else:
                result.append(None)
        while result and result[-1] is None:
            result.pop()
        return result
    if isinstance(val, Node):
        adj = {}
        visited = set()
        stack = [val]
        while stack:
            cur = stack.pop()
            if id(cur) in visited:
                continue
            visited.add(id(cur))
            adj[cur.val] = [n.val for n in cur.neighbors]
            for n in cur.neighbors:
                if id(n) not in visited:
                    stack.append(n)
        return [adj[i] for i in sorted(adj)]
    if isinstance(val, list):
        return [_to_json(v) for v in val]
    return val


def _parse_testcases(example_testcases, meta_data_str):
    if not example_testcases or not example_testcases.strip():
        return []
    meta = json.loads(meta_data_str) if meta_data_str else {}
    params = meta.get('params', [])
    param_count = len(params) or 1
    lines = example_testcases.strip().split('\n')
    lines = [l.strip() for l in lines if l.strip()]

    def _parse_value(raw, param_info):
        val = json.loads(raw)
        ptype = (param_info or {}).get('type', '')
        return _from_json(val, ptype)

    testcases = []
    i = 0
    while i < len(lines):
        args = []
        for j in range(param_count):
            if i + j < len(lines):
                try:
                    args.append(_parse_value(lines[i + j], params[j] if j < len(params) else {}))
                except Exception:
                    try:
                        args.append(ast.literal_eval(lines[i + j]))
                    except Exception:
                        args.append(lines[i + j])
            else:
                args.append(None)
        testcases.append(tuple(args))
        i += param_count
    return testcases


def _returns_none(code, func_name, ret_type=''):
    """判断目标函数是否声明了 `-> None`（即原地修改、无返回值的函数）。"""
    if func_name:
        m = re.search(r'def\s+' + re.escape(func_name) + r'\s*\([\s\S]*?\)\s*->\s*([^\s:]+)', code)
        if m:
            return m.group(1).strip().strip('\'"').lower() in ('none', 'nonetype')
    return ret_type.strip().lower() in ('none', 'nonetype')


def _find_func(namespace, func_name, injected=None):
    """在用户代码里找目标函数。

    injected 是 runner 预置的 name -> 对象（ListNode / typing 导出等），必须跳过它们：
    typing 里的 Text 就是 str，而 str 有 .partition / .count 等方法，否则
    _find_func(ns, 'partition') 会返回空字符串的 str.partition，
    用户自己写的 Solution.partition 永远轮不到，结果就是 ["", "", ""]。
    判断用「值是不是注入的那个对象」，这样用户在代码里重新定义同名顶层函数也算用户的。
    """
    injected = injected or {}

    def _from_user(name, obj):
        return name not in injected or injected[name] is not obj

    func = namespace.get(func_name)
    if func is not None and _from_user(func_name, func):
        return func
    for name, v in namespace.items():
        if not _from_user(name, v):
            continue
        if isinstance(v, type) and hasattr(v, func_name):
            return getattr(v(), func_name)
    for name, v in namespace.items():
        if not _from_user(name, v):
            continue
        if callable(v) and not getattr(v, '__name__', '').startswith('_'):
            fname = getattr(v, '__name__', '')
            if fname in ('_build_list', '_build_tree', '_build_graph', func_name):
                continue
            if isinstance(v, type):
                continue
            return v
    return None


def _emit(obj):
    sys.__stdout__.write(json.dumps(obj, ensure_ascii=False) + '\n')
    sys.__stdout__.flush()


def _user_error_text():
    # 只保留用户代码自己的堆栈帧，过滤掉 runner 自身（offline_runner.py）的帧，
    # 这样报错会直接指向用户文件的行号，而不是 <solution> / offline_runner.py。
    exc_type, exc_value, tb = sys.exc_info()
    te = traceback.TracebackException(exc_type, exc_value, tb)
    runner_file = os.path.realpath(__file__)
    kept = [f for f in te.stack if os.path.realpath(f.filename) != runner_file]
    te.stack = traceback.StackSummary.from_list(kept)
    return ''.join(te.format())


def main():
    payload = json.load(sys.stdin)
    code = payload.get('code', '')
    func_name = payload.get('func_name', '')
    timeout = payload.get('timeout') or 0
    mode = payload.get('mode', 'raw')
    try:
        meta_obj = json.loads(payload.get('meta_str') or '{}')
    except Exception:
        meta_obj = {}
    ret_type = ((meta_obj.get('return') or {}).get('type') or '').lower()
    node_ret = 'listnode' in ret_type or 'treenode' in ret_type
    # `-> None` 说明函数是原地修改的，返回值为 None；此时改对比第一个入参。
    in_place = _returns_none(code, func_name, ret_type)

    namespace = {
        'ListNode': ListNode, 'TreeNode': TreeNode, 'Node': Node,
        '_build_list': _build_list, '_build_tree': _build_tree, '_build_graph': _build_graph,
    }
    filename = payload.get('filename') or '<solution>'
    injected = dict(namespace)
    try:
        exec('from typing import *', namespace)
        injected.update(namespace)
        exec(compile(code, filename, 'exec'), namespace)
    except Exception:
        _emit({'error': 'Compile/Exec Error:\n' + _user_error_text()})
        return

    func = _find_func(namespace, func_name, injected)
    if func is None:
        _emit({'error': 'Function "' + func_name + '" not found in code.'})
        return

    if mode == 'example':
        testcases = _parse_testcases(payload.get('example', ''), payload.get('meta_str', '{}'))
    else:
        raw_tc = payload.get('raw_tc', [])
        types = payload.get('types', [])
        testcases = []
        for tc in raw_tc:
            args = []
            for j, v in enumerate(tc):
                ptype = types[j] if j < len(types) else ''
                args.append(_from_json(v, ptype))
            testcases.append(tuple(args))

    results = []
    for args in testcases:
        input_repr = ', '.join(json.dumps(_to_json(a), default=str) for a in args)
        buf = io.StringIO()
        box = {}

        def run_one():
            try:
                with contextlib.redirect_stdout(buf):
                    box['output'] = func(*args)
            except BaseException:
                box['error'] = _user_error_text()

        th = threading.Thread(target=run_one, daemon=True)
        t0 = time.time()
        th.start()
        if timeout and timeout > 0:
            th.join(timeout)
        else:
            th.join()
        elapsed = time.time() - t0

        if th.is_alive():
            results.append({'input': input_repr, 'output': '', 'stdout': buf.getvalue(),
                            'error': 'Time Limit Exceeded', 'elapsed': elapsed})
            break
        elif 'error' in box:
            results.append({'input': input_repr, 'output': '', 'stdout': buf.getvalue(),
                            'error': box['error'], 'elapsed': elapsed})
            break
        else:
            out = box['output']
            if in_place and args:
                # 原地函数：返回值是 None，真正的结果是被改写的第一个入参。
                out = args[0]
            elif out is None and node_ret:
                # 返回节点类型的函数返回了 None（空链表 / 空树 / 空图），序列化成 []
                out = []
            # 直接放真正的值，让外层 envelope 一次性 JSON 序列化。
            # 不能在这里 json.dumps：那样字符串会变成 '"abc"'、布尔会变成 'true'，
            # 落进 JSON 里就成了字符串，跟 _out.json 里的裸值类型对不上。
            results.append({'input': input_repr, 'output': _to_json(out),
                            'stdout': buf.getvalue(), 'error': None, 'elapsed': elapsed})

    _emit({'results': results})


if __name__ == '__main__':
    main()
