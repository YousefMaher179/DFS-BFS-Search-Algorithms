def dfs(graph, start, target):
    visited = set()
    parent = {start: None}
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)
            
            if node == target:
                path = []
                current = target
                while current is not None:
                    path.append(current)
                    current = parent[current]
                path.reverse()
                
                print(f"Path to {target}: {path}")
                return path

            for neighbor in graph[node]:
                if neighbor not in visited:
                    parent[neighbor] = node
                    stack.append(neighbor)
    
    print(f"Target {target} not found from start {start}")
    return None

graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4],
    3: [1],
    4: [1, 2]
}

dfs(graph, 0, 4)
