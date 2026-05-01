data = [4, 9, 13, 14, 20, 23, 28, 29, 41, 54, 61, 63, 69, 74, 80]
target = 69

def sequential_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

hasil = sequential_search(data, target)

if hasil != -1:
    print("Sequential Search: ditemukan di indeks ke-", hasil + 1)
else:
    print("Sequential Search: tidak ditemukan")