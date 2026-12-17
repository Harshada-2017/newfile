# Merge Sort Implementation
def merge_sort(arr):
    # base case : a list with 0 or 1 elements is sorted
    if len(arr) <= 1:
        return arr
    # divide the array into two sub arrays
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # merge the sorted sub arrays
    return merge(left, right)

def merge(left, right):
    merged = []
    i, j = 0, 0

    # compare elements from left and right sub arrays and merge them in sorted order
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # append any remaining elements from left and right sub arrays
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged