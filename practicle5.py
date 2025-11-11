class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        return key % self.size
    

    def insert(self, key, val):
        idx = self._hash(key)
        for i, (k, _) in enumerate(self.table[idx]):
            if k == key:
                self.table[idx][i] = (key, val)
                print("Updated", key)
                return
        self.table[idx].append((key, val))
        print("Inserted", key)

    def search(self, key):
        for k, v in self.table[self._hash(key)]:
            if k == key:
                print("Found", v)
                return v
        print("Not found")

    def delete(self, key):
        idx = self._hash(key)
        for i, (k, _) in enumerate(self.table[idx]):
            if k == key:
                del self.table[idx][i]
                print("Deleted", key)
                return True
        print("Not found")
        return False

    def display(self):
        for i, chain in enumerate(self.table):
            print(i, ":", chain)

if __name__ == "__main__":
    ht = HashTable()
    while True:
        print("\n1.Insert 2.Search 3.Delete 4.Display 5.Exit")
        c = input("Choice: ")
        if c == '1': ht.insert(int(input("Key: ")), input("Value: "))
        elif c == '2': ht.search(int(input("Key: ")))
        elif c == '3': ht.delete(int(input("Key: ")))
        elif c == '4': ht.display()
        elif c == '5': break
        else: print("Invalid")
