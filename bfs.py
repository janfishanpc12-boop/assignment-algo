from collections import deque

graph = {
    'A': ['B', 'D'],
    'B': ['C', 'F'],
    'C': ['E', 'G'],
    'D': ['F'],
    'E': ['B', 'F'],
    'F': ['A'],
    'G': ['E']
}

for node in graph:
    graph[node] = sorted(graph[node])

def bfs(start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


result = bfs('A')

output = "BFS Traversal Order:\n" + " -> ".join(result)

print(output)

with open("bfs_results.txt", "w") as file:
    file.write(output)

