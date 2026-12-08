
# Hash Table using Chaining

class HashTable:

    def __init__(self, size=10):
        self.size = size
        self.table = [[] for i in range(size)]

    # Hash Function
    def hash_function(self, key):
        return key % self.size

    # Insert Key-Value Pair
    def insert(self, key, value):
        index = self.hash_function(key)

        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                print("Updated key", key)
                return

        self.table[index].append([key, value])
        print("Inserted key", key, "with value", value)

    # Search Key
    def search(self, key):
        index = self.hash_function(key)

        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]

        return None

    # Delete Key
    def delete(self, key):
        index = self.hash_function(key)

        for pair in self.table[index]:
            if pair[0] == key:
                self.table[index].remove(pair)
                print("Deleted key", key)
                return

        print("Key not found")

    # Display Hash Table
    def display(self):
        print("\nHash Table:")

        for i in range(self.size):
            print("Index", i, ":", self.table[i])


# Main Program
ht = HashTable()

ht.insert(15, "apple")
ht.insert(25, "banana")
ht.insert(35, "cherry")

print("Search 25:", ht.search(25))

ht.delete(25)

print("Search 25 after deletion:", ht.search(25))

ht.display()
