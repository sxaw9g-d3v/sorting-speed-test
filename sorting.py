from random import randint
#quick sort
def quicksort(arr):
    if len(arr)<=1:
        return arr

    pivot=arr[len(arr)//2]
    left=[x for x in arr if x<pivot]
    mid=[x for x in arr if x==pivot]
    right=[x for x in arr if x>pivot]

    return quicksort(left)+mid+quicksort(right)
import time
n=int(input('Enter number of elements: '))
arr=[0]*n
min_val=int(input("Enter minimum value: "))
max_val=int(input("Enter maximum value: "))
for i in range(n):
    arr[i]=randint(min_val,max_val)
print(*arr)
print("Array")
arr_copy=arr.copy()
start=time.perf_counter()
#Bubble sort
for i in range(n-1):
    for j in range(n-1-i):
        if arr_copy[j]>arr_copy[j+1]:
            arr_copy[j],arr_copy[j+1]=arr_copy[j+1],arr_copy[j]
end=time.perf_counter()

print(*arr_copy)
print(f'Bubble sort time: {(end-start)*1000:.2f} ms')

#quic ksort
arr_copy=arr.copy()
start=time.perf_counter()
arr_copy=quicksort(arr_copy)
end=time.perf_counter()
print(*arr_copy)
print(f'Quick sort time: {(end-start)*1000:.2f} ms')
start=time.perf_counter()
#Selection sort
arr_copy=arr.copy()
for i in range(n-1):
 imin=i
 for j in range(i+1,n):
     if arr_copy[j]<arr_copy[imin]:
         imin=j
 arr_copy[i],arr_copy[imin]=arr_copy[imin],arr_copy[i]
end=time.perf_counter()
print(*arr_copy)
print(f'Selection sort time: {(end-start)*1000:.2f} ms')
#Built-in sorted
arr_copy=arr.copy()
start=time.perf_counter()
b=sorted(arr_copy)
end=time.perf_counter()
print(*b)
print(f'Built-in sorted time: {(end-start)*1000:.2f} ms')

