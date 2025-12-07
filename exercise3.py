import timeit

# ---------------------------------------------------
# Алгоритм Кнута–Морріса–Пратта (KMP)
# ---------------------------------------------------
def kmp_search(text, pattern):
    def build_lps(pattern):
        lps = [0] * len(pattern)
        i = 1
        length = 0
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps

    lps = build_lps(pattern)
    i = j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
        
        if j == len(pattern):
            return i - j
        elif i < len(text) and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1

# ---------------------------------------------------
# Алгоритм Рабіна–Карпа (Rabin–Karp)
# ---------------------------------------------------
def rabin_karp(text, pattern):
    d = 256
    q = 101

    n = len(text)
    m = len(pattern)

    h = pow(d, m - 1) % q
    p = 0
    t = 0

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                return i
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            if t < 0:
                t += q
    return -1

# ---------------------------------------------------
# Алгоритм Боєра–Мура
# ---------------------------------------------------
def boyer_moore(text, pattern):
    m = len(pattern)
    n = len(text)

    bad_char = {pattern[i]: i for i in range(m)}

    s = 0
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1

        if j < 0:
            return s
        else:
            s += max(1, j - bad_char.get(text[s + j], -1))
    return -1


# ---------------------------------------------------
# Завантаження текстів
# ---------------------------------------------------
with open("article1.txt", "r", encoding="utf-8") as f:
    text1 = f.read()

with open("article2.txt", "r", encoding="utf-8") as f:
    text2 = f.read()

# ---------------------------------------------------
# Підрядки для тестування
# ---------------------------------------------------
existing_sub = "алгоритм"     # існуючий фрагмент
fake_sub = "qwerty123xyz"     # вигаданий фрагмент


# ---------------------------------------------------
# Функція вимірювання часу
# ---------------------------------------------------
def measure(func, text, pattern):
    return timeit.timeit(lambda: func(text, pattern), number=10)


algorithms = {
    "KMP": kmp_search,
    "Boyer–Moore": boyer_moore,
    "Rabin–Karp": rabin_karp
}


# ---------------------------------------------------
# Друк результатів
# ---------------------------------------------------
def evaluate(text, name):
    print(f"\n=== Текст {name} ===")
    for alg_name, alg in algorithms.items():
        t1 = measure(alg, text, existing_sub)
        t2 = measure(alg, text, fake_sub)
        print(f"\nАлгоритм: {alg_name}")
        print(f"  Існуючий підрядок : {t1:.6f} сек")
        print(f"  Неіснуючий        : {t2:.6f} сек")


evaluate(text1, "1")
evaluate(text2, "2")
