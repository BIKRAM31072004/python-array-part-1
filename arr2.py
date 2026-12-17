#Implement binary search
# from array import array
# arr=array("i",[10,20,30,40,50,60,70,80,90,100])
# left=0
# right=len(arr)-1
# n=int(input("enter the no what you search"))
# found=False

# while left <=right:
#     mid=(left+right)//2

#     if arr[mid]==n:
#         print("it found index  is:",mid)
#         found=True
#         break
#     elif arr[mid]<n:
#         left=mid+1
#     else:
#         right=mid-1
# if not found:
#     print("index is not found")    





# from array import array
# arr=array("i",[10,20,30,40,50,60,70,80,90,100])
# n=(int(input("enter no")))
# left=0
# right=len(arr)-1
# found=False

# while left<=right:
#     mid=(left+right)//2
#     if  arr[mid]==n:
#         print("no is founs",mid)
#         found=True
#         break
#     elif(arr[mid]<right):
#         left=len(mid)+1

#     else:
#         right=arr[mid]-1

# if found:
#     print("no is exit")
# else:
#     print("no is don't exit")    
#
#             








# from array import array

# arr = array("i", [50, 60, 70, 40, 10, 30, 20])

# for i in range(len(arr)):
#     for j in range(len(arr) - i - 1):
#         if arr[j] > arr[j + 1]:  # Added 'if' condition
#             arr[j], arr[j + 1] = arr[j + 1], arr[j]  # Fixed swap operator to '='

# print(arr)





# from array import array
# arr=array("i",[10,20,30,40,50,50,40,30,20,10,90])
# arr1=array("i",[])
# for i in arr:
#     if i not in arr1:
#         arr1.append(i)
# print(arr1)        







#Implement selection sort.  
from array import array
arr=array("i",[50,10,80,60,20,90,70,30,40])
for i in range(len(arr)):
    s=i
    for j in range(i+1,len(arr)):
        if arr[j]<arr[s]:
            s=j
    arr[i],arr[s]=arr[s],arr[i]

print(arr)    



 








