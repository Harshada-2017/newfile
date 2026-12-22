
def quickSort(a, low, high):

    if low < high:

        pivot = a[low]
        i = low + 1
        j = high

        while i <= j:

            while i <= high and a[i] <= pivot:
                i += 1

            while j >= low and a[j] > pivot:
                j -= 1

            if i < j:
                temp = a[i]
                a[i] = a[j]
                a[j] = temp

        temp = a[low]
        a[low] = a[j]
        a[j] = temp

        quickSort(a, low, j - 1)
        quickSort(a, j + 1, high)


# Main Program

n = int(input("Enter number of elements: "))

a = list(map(int, input("Enter elements: ").split()))

quickSort(a, 0, n - 1)

print("Sorted array:", a)
