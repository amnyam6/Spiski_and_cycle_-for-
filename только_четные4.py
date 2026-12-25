nums = [3, 8, 15, 22, 7, 10, 0, 41]
evens = []
for n in nums:
 if n % 2 == 0:
    evens.append(n)

print("4. Только чётные:")
print(evens)
print(f"Количество найденных чисел: {len(evens)}")
print()