
# Extendible Hashing

class Bucket:
    def __init__(self, depth, size):
        self.depth = depth
        self.size = size
        self.items = {}

    def is_full(self):
        return len(self.items) >= self.size


class ExtendibleHashTable:

    def __init__(self, bucket_size=2):
        self.global_depth = 1
        self.bucket_size = bucket_size

        b1 = Bucket(1, bucket_size)
        b2 = Bucket(1, bucket_size)

        self.directory = [b1, b2]

    # Hash Function
    def hash_function(self, key):
        return key & ((1 << self.global_depth) - 1)

    # Double Directory
    def double_directory(self):
        self.directory += self.directory
        self.global_depth += 1
        print("Directory doubled")

    # Split Bucket
    def split_bucket(self, index):
        old_bucket = self.directory[index]
        old_depth = old_bucket.depth

        if old_depth == self.global_depth:
            self.double_directory()

        old_bucket.depth += 1
        new_bucket = Bucket(old_bucket.depth, self.bucket_size)

        # Update directory
        for i in range(len(self.directory)):
            if self.directory[i] is old_bucket:
                if (i >> old_depth) & 1:
                    self.directory[i] = new_bucket

        # Redistribute old elements
        old_items = list(old_bucket.items.items())
        old_bucket.items.clear()

        for key, value in old_items:
            new_index = self.hash_function(key)
            self.directory[new_index].items[key] = value

    # Insert
    def insert(self, key, value):
        while True:
            index = self.hash_function(key)
            bucket = self.directory[index]

            if key in bucket.items:
                bucket.items[key] = value
                print("Updated", key, value)
                return

            if not bucket.is_full():
                bucket.items[key] = value
                print("Inserted", key, value, "into bucket", index)
                return

            print("Bucket full. Splitting...")
            self.split_bucket(index)

    # Search
    def search(self, key):
        index = self.hash_function(key)
        bucket = self.directory[index]

        value = bucket.items.get(key)

        if value is not None:
            print("Found key", key, "with value", value)
        else:
            print("Key", key, "not found")

        return value

    # Delete
    def delete(self, key):
        index = self.hash_function(key)
        bucket = self.directory[index]

        if key in bucket.items:
            del bucket.items[key]
            print("Key", key, "deleted")
        else:
            print("Key", key, "not found")

    # Display
    def display(self):
        print("\nGlobal Depth:", self.global_depth)
        print("Directory:")

        seen = set()

        for i, bucket in enumerate(self.directory):
            if id(bucket) not in seen:
                seen.add(id(bucket))
                print("Bucket", i,
                      "Local Depth:", bucket.depth,
                      "Items:", bucket.items)


# Main Program
ht = ExtendibleHashTable(bucket_size=2)

ht.insert(1, "One")
ht.insert(2, "Two")
ht.insert(3, "Three")
ht.insert(4, "Four")
ht.insert(5, "Five")

ht.display()

ht.search(3)

ht.delete(3)

ht.search(3)

ht.display()
