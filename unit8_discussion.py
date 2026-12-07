"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    if start not in graph:
        return []

    visited = set()
    order = []

    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order
    

def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")
    graph = {
        "Library": ["Science Hall", "Gym"],
        "Science Hall": ["Library", "Cafeteria"],
        "Gym": ["Library", "Parking Lot"],
        "Cafeteria": [ "Science Hall", "Dormitory"],
        "Parking Lot": ["Gym", "Dormitory"],
        "Dormitory": ["Cafeteria", "Parking Lot"]

    }
    print("\n=== GRAPH STRUCTURE ===")

    for node, neighbors in graph.items():
        print(node, ":", neighbors)

    print("\n=== BFS TRAVERSAL ===")

    start = "Library"

    print("Starting node:", start)
    print("BFS traversal:", bfs(graph, start))

    graph["Student Center"] = ["Library"]
    graph["Library"].append("Student Center")

    print("\nUpdated BFS after adding Student Center:")
    print(bfs(graph, start))

    print("\n=== EDGE CASE TESTS ===")

    print("Starting from Gym:", bfs(graph, "Gym"))
    print("The traversal order changes with the starting node.")

    print("\nMissing node:", bfs(graph, "Unknown"))
    print("An empty list is returned because the node does not exist.")

    graph["Bookstore"] = []
    print("\nDisconnected node:", bfs(graph, "Bookstore"))
    print("Only the starting node is visited because it has no neighbors.")
    
   


if __name__ == "__main__":
    main()
