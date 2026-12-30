class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:

        adj = defaultdict(list)
        count = {}

        for a, b in trust:
            adj[a].append(b)
            count[b] = 1 + count.get(b, 0)

        for judge in range(1, n + 1):
            if count.get(judge, 0) == n - 1 and judge not in adj:
                return judge
                
        return -1