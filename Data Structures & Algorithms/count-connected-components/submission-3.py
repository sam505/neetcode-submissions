class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i: [] for i in range(n)}
        components = 0
        visit = set()

        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)


        for node in adj:
            if node in visit:
                continue

            components += 1
            stack = [node]
            visit.add(node)
            while stack:
                current = stack.pop()
                for child in adj[current]:
                    if child not in visit:
                        visit.add(child)
                        stack.append(child)

        return components
