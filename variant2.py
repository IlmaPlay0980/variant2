import random
import time
import sys

sys.setrecursionlimit(3000)

def shell_sort(arr):
    n = len(arr)
    gap = n // 2
    operations = 0
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
                operations += 1
            arr[j] = temp
            operations += 1
        gap //= 2
    return operations

def quick_sort(arr):
    global operations
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    operations += len(arr)
    return quick_sort(left) + middle + quick_sort(right)

def main():
    print("N | Shell_Time | Shell_Op | Quick_Time | Quick_Op")
    for n in range(100, 1050, 50):
        data = [random.randint(10, 100) for _ in range(n)]

        arr1 = data.copy()
        start = time.time()
        op1 = shell_sort(arr1)
        t1 = time.time() - start

        arr2 = data.copy()
        global operations
        operations = 0
        start = time.time()
        quick_sort(arr2)
        t2 = time.time() - start
        op2 = operations

        print(f"{n:<5} | {t1:.6f}s | {op1:<9} | {t2:.6f}s | {op2}")

if __name__ == "__main__":
    main()
