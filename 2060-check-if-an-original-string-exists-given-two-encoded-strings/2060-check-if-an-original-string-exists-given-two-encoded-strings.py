class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def parse(s: str):
            res = []
            i, n = 0, len(s)
            while i < n:
                if s[i].isdigit():
                    j = i
                    while j < n and s[j].isdigit():
                        j += 1
                    num = int(s[i:j])
                    vals = {num}
                    if len(s[i:j]) == 2:
                        vals.add(num // 10 + num % 10)
                    elif len(s[i:j]) == 3:
                        a, b, c = int(s[i]), int(s[i + 1]), int(s[i + 2])
                        vals.update({a + b + c, a * 10 + b + c, a + b * 10 + c})
                    res.append(vals)
                    i = j
                else:
                    res.append(s[i])
                    i += 1
            return res

        t1, t2 = parse(s1), parse(s2)
        n1, n2 = len(t1), len(t2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0
            if i < n1 and isinstance(t1[i], set):
                return any(dfs(i + 1, j, diff + v) for v in t1[i])
            if j < n2 and isinstance(t2[j], set):
                return any(dfs(i, j + 1, diff - v) for v in t2[j])
            if diff > 0:
                if j == n2:
                    return False
                return dfs(i, j + 1, diff - 1)
            if diff < 0:
                if i == n1:
                    return False
                return dfs(i + 1, j, diff + 1)
            if i < n1 and j < n2 and t1[i] == t2[j]:
                return dfs(i + 1, j + 1, 0)
            return False

        return dfs(0, 0, 0)