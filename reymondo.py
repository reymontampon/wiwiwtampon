# ==============================================
# Assessment 3.7: Sorting Algorithms
# Full Name: REYMON TAMPON
# ==============================================

# --------------------------
# 1. Process the Name
# --------------------------
full_name = "REYMON TAMPON"

# Remove spaces
no_spaces = full_name.replace(" ", "")

# Remove duplicates while preserving order
unsorted_array = []
for char in no_spaces:
    if char not in unsorted_array:
        unsorted_array.append(char)

# Create a copy for sorting
sorted_array = unsorted_array.copy()

# --------------------------
# 2. Bubble Sort Function
# --------------------------
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Sort the array
bubble_sort(sorted_array)

# --------------------------
# 3. Display Results
# --------------------------
print("=" * 50)
print("Full Name:", full_name)
print("Unsorted Array:", unsorted_array)
print("Sorted Array:  ", sorted_array)
print("=" * 50)
