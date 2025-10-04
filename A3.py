L=[8,4,3,7,6,1,9,0]
print("Original List :",L)

count=0

for i in L:
    count += i

avg=count/len(L)

print("Sum of elements :",count)
print("Average of elements : ",avg)

L.sort()

print("Smallest element is :",L[0])
print("Largest element is :",L[-1])
