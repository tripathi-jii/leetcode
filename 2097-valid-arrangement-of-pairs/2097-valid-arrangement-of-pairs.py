class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        start = pairs[0][0]
        for u in outdegree:
            if outdegree[u] - indegree[u] == 1:
                start = u
                break

        stack = [start]
        path = []

        while stack:
            u = stack[-1]
            if graph[u]:
                stack.append(graph[u].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]