from collections import deque

class Graph:
    def __init__(self):
        self.adj = {}

    def input_data(self):
        n = int(input("\nEnter number of cities: "))
        cities = [input(f"City {i+1}: ") for i in range(n)]
        self.adj = {c: [] for c in cities}

        m = int(input("Enter number of routes: "))
        print("Enter routes (e.g., A B):")
        for _ in range(m):
            u, v = input().split()
            if u in self.adj and v in self.adj:
                self.adj[u].append(v)
                self.adj[v].append(u)
            else:
                print(f"Error: {u} or {v} invalid city.")

    def display(self):
        print("\nAdjacency List:")
        for c, nbrs in self.adj.items():
            print(f"{c} -> {nbrs}")

    def bfs(self, start):
        if start not in self.adj: 
            print(f"{start} not found."); return
        vis, q, order = set(), deque([start]), []
        while q:
            node = q.popleft()
            if node not in vis:
                vis.add(node); order.append(node)
                for n in self.adj[node]:
                    if n not in vis: q.append(n)
        print("BFS visiting sequence:", " -> ".join(order))

    def dfs(self, start):
        if start not in self.adj:
            print(f"{start} not found."); return
        vis, order = set(), []
        def dfs_rec(v):
            vis.add(v); order.append(v)
            for n in self.adj[v]:
                if n not in vis: dfs_rec(n)
        dfs_rec(start)
        print("DFS visiting sequence:", " -> ".join(order))

def main():
    g = Graph()
    while True:
        print("\nGRAPH TRAVERSAL MENU")
        print("1.Input  2.Display  3.BFS  4.DFS  5.Exit")
        c = input("Choice: ")
        if c == '1': g.input_data()
        elif c == '2': g.display()
        elif c == '3': g.bfs(input("Start city: "))
        elif c == '4': g.dfs(input("Start city: "))
        elif c == '5': print("Exiting..."); break
        else: print("Invalid choice!")

if __name__ == "__main__":
    main()
