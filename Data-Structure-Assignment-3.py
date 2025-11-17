class Building:
    def __init__(self, bid, name, location):
        self.id = bid
        self.name = name
        self.location = location


# ==================== BST =====================
class BSTNode:
    def __init__(self, building):
        self.data = building
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, node, b):
        if node is None:
            return BSTNode(b)
        if b.id < node.data.id:
            node.left = self.insert(node.left, b)
        else:
            node.right = self.insert(node.right, b)
        return node

    def insert_building(self, b):
        self.root = self.insert(self.root, b)

    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.data.id, node.data.name)
            self.inorder(node.right)

    def preorder(self, node):
        if node:
            print(node.data.id, node.data.name)
            self.preorder(node.left)
            self.preorder(node.right)

    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.data.id, node.data.name)


# ==================== AVL =====================
class AVLNode:
    def __init__(self, b):
        self.data = b
        self.left = None
        self.right = None
        self.height = 1


class AVL:
    def __init__(self):
        self.root = None

    def h(self, n):
        return n.height if n else 0

    def bal(self, n):
        return self.h(n.left) - self.h(n.right)

    def right_rot(self, y):
        x = y.left
        t = x.right
        x.right = y
        y.left = t
        y.height = max(self.h(y.left), self.h(y.right)) + 1
        x.height = max(self.h(x.left), self.h(x.right)) + 1
        return x

    def left_rot(self, x):
        y = x.right
        t = y.left
        y.left = x
        x.right = t
        x.height = max(self.h(x.left), self.h(x.right)) + 1
        y.height = max(self.h(y.left), self.h(y.right)) + 1
        return y

    def insert(self, node, b):
        if not node:
            return AVLNode(b)

        if b.id < node.data.id:
            node.left = self.insert(node.left, b)
        else:
            node.right = self.insert(node.right, b)

        node.height = 1 + max(self.h(node.left), self.h(node.right))
        balance = self.bal(node)

        # LL
        if balance > 1 and b.id < node.left.data.id:
            return self.right_rot(node)
        # RR
        if balance < -1 and b.id > node.right.data.id:
            return self.left_rot(node)
        # LR
        if balance > 1 and b.id > node.left.data.id:
            node.left = self.left_rot(node.left)
            return self.right_rot(node)
        # RL
        if balance < -1 and b.id < node.right.data.id:
            node.right = self.right_rot(node.right)
            return self.left_rot(node)

        return node

    def insert_building(self, b):
        self.root = self.insert(self.root, b)


# =============== GRAPH ==================
class Graph:
    def __init__(self, n):
        self.n = n
        self.mat = [[0]*n for _ in range(n)]
        self.adj = [[] for _ in range(n)]

    def add_edge(self, u, v, w):
        self.mat[u][v] = w
        self.mat[v][u] = w
        self.adj[u].append((v, w))
        self.adj[v].append((u, w))

    def bfs(self, start):
        from collections import deque
        q = deque([start])
        vis = [0]*self.n
        vis[start] = 1
        print("BFS:", end=" ")
        while q:
            x = q.popleft()
            print(x, end=" ")
            for nxt, _ in self.adj[x]:
                if not vis[nxt]:
                    vis[nxt] = 1
                    q.append(nxt)
        print()

    def dfs(self, start):
        vis = [0]*self.n

        def f(x):
            vis[x] = 1
            print(x, end=" ")
            for nxt, _ in self.adj[x]:
                if not vis[nxt]:
                    f(nxt)

        print("DFS:", end=" ")
        f(start)
        print()

    def dijkstra(self, src):
        import heapq
        dist = [10**9]*self.n
        dist[src] = 0
        pq = [(0, src)]
        while pq:
            d, node = heapq.heappop(pq)
            if d > dist[node]:
                continue
            for nxt, w in self.adj[node]:
                if dist[nxt] > d + w:
                    dist[nxt] = d + w
                    heapq.heappush(pq, (dist[nxt], nxt))
        return dist

    def kruskal(self):
        edges = []
        for u in range(self.n):
            for v, w in self.adj[u]:
                if u < v:
                    edges.append((w, u, v))
        edges.sort()

        parent = list(range(self.n))

        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x

        mst = []
        for w, u, v in edges:
            ru = find(u)
            rv = find(v)
            if ru != rv:
                parent[ru] = rv
                mst.append((u, v, w))
        return mst


# =============== Expression Tree ==================
class ExpNode:
    def __init__(self, v):
        self.val = v
        self.left = None
        self.right = None


class ExpressionTree:
    def build(self, exp):
        st = []
        for ch in exp:
            if ch.isdigit():
                st.append(ExpNode(ch))
            else:
                r = st.pop()
                l = st.pop()
                node = ExpNode(ch)
                node.left = l
                node.right = r
                st.append(node)
        return st[-1]

    def eval(self, node):
        if node.val.isdigit():
            return int(node.val)
        a = self.eval(node.left)
        b = self.eval(node.right)
        if node.val == '+': return a + b
        if node.val == '-': return a - b
        if node.val == '*': return a * b
        if node.val == '/': return a // b


# ===========================
# Example Usage (Can remove in final submission)
# ===========================

if __name__ == "__main__":
    # sample buildings
    b1 = Building(10, "Admin", "North Wing")
    b2 = Building(5, "Library", "Central")
    b3 = Building(20, "Hostel", "South Wing")

    bst = BST()
    bst.insert_building(b1)
    bst.insert_building(b2)
    bst.insert_building(b3)

    print("BST Inorder:")
    bst.inorder(bst.root)

    avl = AVL()
    avl.insert_building(b1)
    avl.insert_building(b2)
    avl.insert_building(b3)

    graph = Graph(4)
    graph.add_edge(0,1,4)
    graph.add_edge(1,2,3)
    graph.add_edge(2,3,2)
    graph.add_edge(0,3,7)

    graph.bfs(0)
    graph.dfs(0)

    print("Dijkstra:", graph.dijkstra(0))
    print("Kruskal:", graph.kruskal())

    exp = ExpressionTree()
    root = exp.build("23+5*")
    print("Expression Value:", exp.eval(root))