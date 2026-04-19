class HashMap:
    def __init__(self, size):
        self.size = size
        self.table = [None] + self.size

    def get_index(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        index = self.get_index(key)
        self.table[index] = (key, value)

