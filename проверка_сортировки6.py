def check_sorted(arr):
 for i in range(len(arr) - 1):
    if arr[i] > arr[i + 1]:
        print("not sorted")
    return
 print("sorted")

print("6. Проверка сортировки:")
print("Список [1, 3, 3, 7, 9]:", end=" ")
check_sorted([1, 3, 3, 7, 9])

print("Список [2, 5, 4, 8]:", end=" ")
check_sorted([2, 5, 4, 8])

print("Список [6]:", end=" ")
check_sorted([6])