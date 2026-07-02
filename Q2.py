def reverse_subarrays(arr, operations):
    for left, right in operations:
        while left < right:
            # Swap the elements
            temp = arr[left]
            arr[left] = arr[right]
            arr[right] = temp

            left += 1
            right -= 1

    return arr


# Main Program
size = int(input("Enter array size: "))

arr = []
print("Enter the array elements:")
for _ in range(size):
    arr.append(int(input()))

num_operations = int(input("Enter number of operations: "))

operations = []
for _ in range(num_operations):
    left = int(input("Enter left index: "))
    right = int(input("Enter right index: "))
    operations.append((left, right))

answer = reverse_subarrays(arr, operations)

print("Final Array:", answer)