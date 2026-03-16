from array import *

Array = array('i',[0,1,2,3,4,5,6,7,8,9])

for x in Array:
    print(x,end = ' ')

print('\n')

CopyArr = array(Array.typecode,(x for x in Array))

for x in CopyArr:
    print(x,end=' ')
print('\n')

CopyArr.append(100)
CopyArr.insert(1,200)
for x in CopyArr:
    print(x,end=' ')
print('\n')

CopyArr.pop()#we can give value in pop(val)
for x in CopyArr:
    print(x,end=' ')
print('\n')

CopyArr.remove(200)

CopyArr.reverse()
for x in CopyArr:
    print(x,end=' ')
print('\n')

#array slicing
arr1 = array('i',[1,2,5,8,9,6,34,6])

#if you want from user
# n = int(input("Enter no."))

# for x in range(0,n):
#     arr1.append(print("Enter no.: "))

print(arr1[0:4])# first 4 no.
print(arr1[-1:-5:-1])#last 4 no.
print(arr1[4:-2])#from first 4 to third last no.
print(arr1[0:8:2])#2's diff.
print(arr1[::-1])

print(arr1.index(34))# finding index