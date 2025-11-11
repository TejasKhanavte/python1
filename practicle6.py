class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size
        self.DELETED = "<deleted>"

    def _hash(self, key): 
        return key % self.size

    def insert(self, key):
        i = self._hash(key)
        start = i
        while self.table[i] not in (None, self.DELETED):
            if self.table[i] == key:
                print(f"Key {key} already exists at index {i}.")
                return
            i = (i + 1) % self.size
            if i == start:
                print("Table full. Cannot insert.")
                return
        self.table[i] = key
        print(f"Key {key} inserted at index {i}.")

    def search(self, key):
        i = self._hash(key)
        start = i
        while self.table[i] is not None:
            if self.table[i] == key:
                print(f"Key {key} found at index {i}.")
                return i
            i = (i + 1) % self.size
            if i == start:
                break
        print(f"Key {key} not found.")
        return -1

    def delete(self, key):
        i = self._hash(key)
        start = i
        while self.table[i] is not None:
            if self.table[i] == key:
                self.table[i] = self.DELETED
                print(f"Key {key} deleted from index {i}.")
                return
            i = (i + 1) % self.size
            if i == start:
                break
        print(f"Key {key} not found for deletion.")

    def display(self):
        print("\nHash Table:")
        for i, val in enumerate(self.table):
            print(f"Index {i}: {val}")
        print("----------------")

def main():
    ht = HashTable(int(input("Enter hash table size: ")))
    while True:
        print("\n1.Insert  2.Search  3.Delete  4.Display  5.Exit")
        c = int(input("Enter choice: "))
        if c == 1:
            ht.insert(int(input("Enter key: ")))
        elif c == 2:
            ht.search(int(input("Enter key: ")))
        elif c == 3:
            ht.delete(int(input("Enter key: ")))
        elif c == 4:
            ht.display()
        elif c == 5:
            print("Exiting..."); break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
