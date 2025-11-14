from queue import Queue

def bfs(graph, start, target):
    q = Queue()
    q.put((start, [start]))
    visited = {node: False for node in graph}
    visited[start] = True

    while not q.empty():
        node, path = q.get()
        
        if node == target:
            print(f"Path to {target}: {path}")
            return path
        
        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                q.put((neighbor, path + [neighbor]))
    
    print(f"Target {target} not found from start {start}")
    return None


graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4],
    3: [1],
    4: [1, 2]
}
bfs(graph, 0, 4)
