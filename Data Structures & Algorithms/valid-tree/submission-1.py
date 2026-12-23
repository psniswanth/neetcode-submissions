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

        print(graph)

        return None