import numpy as np

arr = np.linspace(0, 9, 10, dtype=int)
print("Original array: ")
print(arr)

arr2 = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print("\nOriginal array 2: ")
print(arr2)

new_arr = np.where(arr%2 == 1, -1, arr)
print("\nArray with odd numbers replaced by -1: ")
print(new_arr)

arr_2d = arr.reshape(2, 5)
print("\n2D array with two rows: ")
print(arr_2d)

even_sum = 0
for num in arr:
    if num % 2 == 0:
        even_sum += num

print(f"\nSum of all even numbers: {even_sum}")