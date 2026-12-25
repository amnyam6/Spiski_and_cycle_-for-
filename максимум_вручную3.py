numbers = [17, -4, 32, 8, 32, 0, 15]
max_value = numbers[0]
max_index = 0

for i in range(1, len(numbers)):
 if numbers[i] > max_value:
    max_value = numbers[i]
    max_index = i

print("3. Максимум вручную:")
print(f"Наибольший элемент: {max_value}")
print(f"Индекс первого вхождения: {max_index}")
print()