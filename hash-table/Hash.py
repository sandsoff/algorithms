class HashTable:
    def __init__(self, size=16):
        self.size = size
        self.table = [[] for _ in range(size)]
        self.count = 0

    def _hash(self, key):
        h = 0
        for ch in str(key):
            h = (h * 31 + ord(ch)) % self.size
        return h

    def insert(self, key, value):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        self.table[index].append((key, value))
        self.count += 1

    def search(self, key):
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

    def delete(self, key):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index].pop(i)
                self.count -= 1
                return True
        return False

    def __repr__(self):
        items = []
        for bucket in self.table:
            items.extend(bucket)
        return '{' + ', '.join(f'{k}: {v}' for k, v in items) + '}'

def word_frequency(text):
    ht = HashTable(size=32)
    words = text.lower().split()
    for word in words:
        word = word.strip('.,!?;:"\'-')
        if not word:
            continue
        count = ht.search(word)
        if count is None:
            ht.insert(word, 1)
        else:
            ht.insert(word, count + 1)
    return ht

text = "лес лес поле поле поле река лес"
ht = word_frequency(text)
print('лес:', ht.search('лес'))
print('поле:', ht.search('поле'))
print('река:', ht.search('река'))
