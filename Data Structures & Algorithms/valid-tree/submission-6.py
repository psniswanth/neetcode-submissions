class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if (len(edges))!=(n-1): return False 

        graph = {}
        for i in range(n):
            graph[i] = []

        for edge in edges:
            fromm = edge[0]
            to = edge[1]

            graph[fromm].append(to)
            graph[to].append(fromm)

        visited = [False]* n

        def dfs(node,parent):
            visited[node] = True

            for nei in graph[node]:
                if not visited[nei]:
                    if dfs(nei,node):
                        return True

                elif nei!=parent:
                    return True
            return False

        for i in range(n):
            if not visited[i]:
                if dfs(i,-1):
                    return False

        return True