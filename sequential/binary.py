data = [4, 9, 13, 14, 20, 23, 28, 29, 41, 54, 61, 63, 69, 74, 80]
target = 69

def binary_search(a, x):
    l, h = 0, len(a)-1
    while l <= h:
        m = (l + h) // 2
        if a[m] == x: return m
        l, h = (m+1, h) if a[m] < x else (l, m-1)
    return -1

i = binary_search(data, target)
print("Ditemukan di indeks ke-", i+1 if i != -1 else "Tidak ditemukan")