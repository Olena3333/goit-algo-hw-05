class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]

        if self.table[key_hash] is None:
            self.table[key_hash] = [key_value]
            return True
        else:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    pair[1] = value
                    return True
            self.table[key_hash].append(key_value)
            return True

    def get(self, key):
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    return pair[1]
        return None

    def delete(self, key):
        key_hash = self.hash_function(key)

        bucket = self.table[key_hash]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                return True  # Успішно видалено
        return False  # Ключ не знайдено



# Тестуємо хеш-таблицю
H = HashTable(5)
H.insert("cat", 1)
H.insert("dog", 2)
H.insert("fox", 3)

print(H.get("cat"))   # Виведе: 1
print(H.get("dog"))   # Виведе: 2
print(H.get("fox"))   # Виведе: 3


# Tести для видалення

# 1. Видаляємо існуючий ключ
print("Delete 'dog':", H.delete("dog"))   # True
print("Get 'dog':", H.get("dog"))         # None

# 2. Спробуємо видалити ключ, якого немає в таблиці
print("Delete 'lion':", H.delete("lion"))  # False

# 3. Перевіримо, що інші значення лишилися
print("Get 'cat':", H.get("cat"))   # 1
print("Get 'fox':", H.get("fox"))   # 3