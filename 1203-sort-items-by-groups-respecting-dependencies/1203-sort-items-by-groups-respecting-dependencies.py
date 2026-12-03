
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:

        # Give every ungrouped item its own group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Graphs and indegrees
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort helper
        def topo_sort(graph, indegree, size):
            q = deque(i for i in range(size) if indegree[i] == 0)
            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == size else []

        # Sort groups
        group_order = topo_sort(group_graph, group_indegree, m)

        if not group_order:
            return []

        # Sort items
        item_order = topo_sort(item_graph, item_indegree, n)

        if not item_order:
            return []

        # Collect sorted items by group
        grouped_items = defaultdict(list)

        for item in item_order:
            grouped_items[group[item]].append(item)

        # Build final answer
        ans = []

        for g in group_order:
            ans.extend(grouped_items[g])

        return ans
