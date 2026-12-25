grades = [5, 4, 3, 5, 5, 4, 2]
total = 0
count = 0
for grade in grades:
 total += grade
 count += 1
average = total / count

print("2. Средний балл:")
print(f"Сумма оценок: {total}")
print(f"Средний балл: {average:.2f}")
print()