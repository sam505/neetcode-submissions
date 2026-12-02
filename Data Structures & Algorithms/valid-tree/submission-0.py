class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
        Given n nodes to n-1, list of unidirected edges, 
        check if edges make up a valid tree

        Input: n = 5, edges = [[0, 1], [0, 2], [0, 3], [1, 4]]
        {
        0: [1, 2, 3],
        1: [0, 4],
        2: [0],
        3: [0],
        4: [1]
        }
        Output: true

        Input: n =5, edges = [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]
        {
        0: [1],
        1: [0, 2, 3, 4],
        2: [1, 3],
        3: [1, 2],
        4: [1]
        }
        Output: false

        No duplicates

        Space & Time Complexity O(V + E) and O(V + E) 
        V - number of vertices, E - number of edges
        """
        if not n:
            return True

        adj = {i: [] for i in range(n)}
        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        visit = set()
        def dfs(i: int, prev: int):
            if i in visit:
                return False
            visit.add(i)

            for j in adj[i]:
                if j == prev:
                    continue

                if not dfs(j, i):
                    return False
            return True

        return dfs(0, -1) and n == len(visit)
        


