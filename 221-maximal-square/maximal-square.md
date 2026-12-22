# 221. Maximal Square

**Difficulty**: Medium

**Tags**: Array, Dynamic Programming, Matrix

---

Given an `m x n` binary `matrix` filled with `0`&#39;s and `1`&#39;s, *find the largest square containing only* `1`&#39;s *and return its area*.

 
Example 1:
![](../.cache/images/maximal-square/1.jpg)

```

**Input:** matrix = [[&quot;1&quot;,&quot;0&quot;,&quot;1&quot;,&quot;0&quot;,&quot;0&quot;],[&quot;1&quot;,&quot;0&quot;,&quot;1&quot;,&quot;1&quot;,&quot;1&quot;],[&quot;1&quot;,&quot;1&quot;,&quot;1&quot;,&quot;1&quot;,&quot;1&quot;],[&quot;1&quot;,&quot;0&quot;,&quot;0&quot;,&quot;1&quot;,&quot;0&quot;]]
**Output:** 4

```

Example 2:
![](../.cache/images/maximal-square/2.jpg)

```

**Input:** matrix = [[&quot;0&quot;,&quot;1&quot;],[&quot;1&quot;,&quot;0&quot;]]
**Output:** 1

```

Example 3:

```

**Input:** matrix = [[&quot;0&quot;]]
**Output:** 0

```

 
**Constraints:**

	`m == matrix.length`
	`n == matrix[i].length`
	`1 <= m, n <= 300`
	`matrix[i][j]` is `&#39;0&#39;` or `&#39;1&#39;`.

