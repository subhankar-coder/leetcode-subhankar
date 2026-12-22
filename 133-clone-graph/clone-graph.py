class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


from typing import Optional


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        if node is None:
            return None
        cloned = {}

        def dfs(curr):
            if curr in cloned:
                return cloned[curr]
            cloned[curr] = Node(curr.val)
            for neighbor in curr.neighbors:
                cloned[curr].neighbors.append(dfs(neighbor))

            return cloned[curr]

        return dfs(node)


if __name__ == "__main__":
    solution = Solution()
    print(solution.cloneGraph(Node(1)))
