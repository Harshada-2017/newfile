
def Bubble_Sort(a, n):

    for i in range(n):
        for j in range(0, n-i-1):

            if a[j] > a[j+1]:
                temp = a[j]
                a[j] = a[j+1]
                a[j+1] = temp


def Binary_Search(a, n, key):

    low = 0
    high = n - 1

    while low <= high:

        mid = (low + high) // 2

        if a[mid] == key:
            return mid

        elif a[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return -1


# Main Program

n = int(input("Enter number of elements: "))

a = list(map(int, input("Enter elements: ").split()))

print("Original array:", a)

Bubble_Sort(a, n)

print("Sorted array:", a)

key = int(input("Enter element to search: "))

result = Binary_Search(a, n, key)

if result == -1:
    print("Element not found")
else:
    print("Element found at position:", result + 1)
