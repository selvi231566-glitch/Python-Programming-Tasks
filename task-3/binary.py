a = [1, 3, 5, 7, 9]
key = 5
low = 0
high = len(a) - 1
while low <= high:
    mid = (low + high) // 2
    if a[mid] == key:
        print("Element found at index", mid)
        break
    elif a[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Element not found")