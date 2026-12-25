original = [1, 2, 3, 4]
if original:
 new_list = [original[-1]] + original[:-1]
else:
 new_list = []

print("5.1 Циклический сдвиг (новый список):")
print(f"Исходный: {original}")
print(f"Результат: {new_list}")