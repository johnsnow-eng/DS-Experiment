
from collections import deque

locations = ['A', 'B', 'C', 'D']

# DFS using Adjacency Matrix
adj_matrix = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]

location_index = {name: i for i, name in enumerate(locations)}

def dfs_matrix(start):
    visited = [False] * len(locations)
    result = []

    def dfs(node):
        visited[node] = True
        result.append(locations[node])

        for neighbour in range(len(adj_matrix)):
            if adj_matrix[node][neighbour] == 1 and not visited[neighbour]:
                dfs(neighbour)

    dfs(location_index[start])
    return result


# BFS using Adjacency List
adj_list = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}

def bfs_list(start):
    visited = set()
    queue = deque([start])
    result = []

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.add(node)
            result.append(node)

            for neighbour in adj_list[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

    return result


# Menu
while True:
    print("\n===== MENU =====")
    print("1. DFS")
    print("2. BFS")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        print("DFS Traversal:", dfs_matrix('A'))

    elif choice == '2':
        print("BFS Traversal:", bfs_list('A'))

    elif choice == '3':
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
