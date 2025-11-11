class Node:
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        def _ins(node, key):
            if not node: return Node(key)
            if key < node.key: node.left = _ins(node.left, key)
            elif key > node.key: node.right = _ins(node.right, key)
            else: print(f"Value {key} already exists.")
            return node
        self.root = _ins(self.root, key)

    def search(self, key):
        cur = self.root
        while cur:
            if cur.key == key: return True
            cur = cur.left if key < cur.key else cur.right
        return False

    def delete(self, key):
        def _del(node, key):
            if not node: return None
            if key < node.key: node.left = _del(node.left, key)
            elif key > node.key: node.right = _del(node.right, key)
            else:
                if not node.left: return node.right
                if not node.right: return node.left
                t = node.right
                while t.left: t = t.left
                node.key, node.right = t.key, _del(node.right, t.key)
            return node
        self.root = _del(self.root, key)

    def inorder(self, node=None):
        if node is None: node = self.root
        if not node: return
        self.inorder(node.left); print(node.key, end=" "); self.inorder(node.right)

def main():
    bst = BST()
    while True:
        print("\nBinary Search Tree Operations:")
        print("1.Insert  2.Delete  3.Search  4.Display(Inorder)  5.Exit")
        ch = input("Enter choice: ")
        if ch == '1': bst.insert(int(input("Enter value: ")))
        elif ch == '2':
            k = int(input("Enter value to delete: "))
            if bst.search(k): bst.delete(k); print(f"Value {k} deleted.")
            else: print(f"Value {k} not found.")
        elif ch == '3':
            k = int(input("Enter value to search: "))
            print(f"Value {k} {'found' if bst.search(k) else 'not found'} in the tree.")
        elif ch == '4':
            print("Inorder Traversal:", end=" "); bst.inorder(); print()
        elif ch == '5': print("Exiting program."); break
        else: print("Invalid choice!")

if __name__ == "__main__":
    main()
