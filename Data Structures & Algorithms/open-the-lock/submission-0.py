class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        move = 0
        adj = defaultdict(list)
        visited = set()
        dead = set(deadends)

        for i in range(10):
            if i == 0:
                a, b = 9, 1
            elif i == 9:
                a, b = 8, 0
            else:
                a, b = i - 1, i + 1
            adj[str(i)].append(str(a))
            adj[str(i)].append(str(b))
        
        q = deque(["0000"])
        visited.add("0000")

        if q[0] in dead:
            return -1

        while q:
            for _ in range(len(q)):
                node = q.popleft()
                if node == target:
                    return move
                for i in range(len(node)):
                    inc, dec = adj[node[i]][0], adj[node[i]][1]
                    new_inc, new_dec = node[:i] + inc + node[i+1:], node[:i] + dec + node[i+1:]
                    for new in (new_inc, new_dec):
                        if new not in visited and new not in dead:
                            visited.add(new)
                            q.append(new)
            move += 1
        return -1