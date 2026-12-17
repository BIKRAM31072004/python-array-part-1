# from array import array
# arr=array("i",[10,20,30,40,50,60,70,80,90,100])
# n=int(input("enter the no what you search..."))
# left=0
# right=len(arr)-1
# found=False
# while left<=right:
#     mid=(left+right)//2

#     if arr[mid]==n:
#         # print("no is exit")
#         found=True
#         break
#     elif arr[mid]<n:
#         left=mid+1
#     else:
#         right=mid-1

# if found:
#     print("no is found")



# bobble sort
# from array import array
# arr=array("i",[50,30,60,80,10,90,40,20,70])

# for i in range( len(arr)):
#     for j in range(len(arr)-i-1):
#         if arr[j]>arr[j+1] :
#             arr[j],arr[j+1]=arr[j+1],arr[j]
# print(arr)




 
# from array import array
# arr=array("i",[50,30,60,80,10,90,40,20,70])
# for i in range(len(arr)):
#     p=i
#     for j in range(i+1,len(arr)):
#         if arr[j]<arr[p]:
#             p=j
#     arr[i],arr[p]=arr[p],arr[i]
# print(arr)            







# from array import array
# arr=array("i",[30,10,40,20,50])
# for i in range(1,len(arr)):
#     key=arr[i]
#     j=i-1
#     while j>=0 and  arr[j]>key:
#         arr[j+1]=arr[j]
#         j-=1
#     arr[j+1]=key
# print(arr)    
# print(arr)







# from array import array
# arr=array("i",[50,30,10,20,40])
# for i in range(1,len(arr)):
#     key=arr[i]
#     j=i-1
#     while j>=0 and arr[j]>key:
#         arr[j+1]=arr[j]
#         j=j-1
#     arr[j+1]=key
# print(arr)        




# from array import array
# arr=array("i",[])
# ni=int(input("enter the no how many element enter"))
# while ni>0:
#     iup=int(input(f"enter the no {ni} element :"))
#     arr.append(iup)
#     ni-=1
# for i in range(len(arr)):
#     for j in range(len(arr)-1-i):
#         if arr[j]>arr[j+1]:
#             arr[j],arr[j+1]=arr[j+1], arr[j]
# print(arr[-3:])            






#Find two numbers whose sum equals a given target.

# li=[]
# ini=int(input("enter the no how many list element enter"))
# onp=int(input("enetr the no "))
# while ini>0:
#     inp=int(input(f" enter the {ini} element :"))
#     li.append(inp)
#     ini-=1
# count=0
# for i in li:
#     for j in li:
#         if i+j==onp:
#             print(f"{i}+{j}={onp}")
#             count+=1
# print(count)                








# from array import array

# arr = array("i", [-2, 1, -3, 4, -1, 2, 1, -5, 4])

# current = arr[0]
# maximum = arr[0]

# for i in range(1, len(arr)):
#     current = max(arr[i], current + arr[i])
#     maximum = max(maximum, current)

# print("Maximum sum:", maximum)
