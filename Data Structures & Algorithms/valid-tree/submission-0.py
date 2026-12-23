class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = {}

        for edge in edges:
            fromm = edge[0]
            to = edge[1]

            if (graph[fromm]):
                graph[fromm].append(to)
            else:
                graph[fromm] = [to]

        print(graph)

        return None