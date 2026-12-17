# from array import  array

# arr=array("i" ,[10,20,30,40,50])
# print(arr)
# print(type(arr))




#Take 5 numbers from the user and store them in an array.
# from array import array
# arr=array('i')
# for i in range(5):
#     f=int(input("enter no"))
#     arr.append(f)
# print(arr)    
# print(type(arr))
# print(len(arr))






# #Find the sum of all elements in an array.
# from array import array
# total=0
# count=0
# arr=array("i")
# a=int(input("tnter the no"))
# for i in range(a):
#     b=int(input("enter the no"))
#     arr.append(b)
#     total+=b
#     count+=1

# avg=total//count
# print(avg)






# #Find the largest element in an array.
# from array import array

# arr=array("i")
# a=int(input("tnter the no"))
# for i in range(a):
#     b=int(input("enter the no"))
#     arr.append(b)
# c=max(arr)   
# print(c) 





# from array import array
# a=int(input("enter the how many element"))
# arr=array('i')
# for i in range(a):
#     b= int(input(f"enter the {a} no"))
#     arr.append(b)

# maxi=arr[0]
# for p in arr:
#     if p>maxi:
#         maxi=p
# print(maxi)        






#Print the elements at even indexes.
# from array import array
# arr=array("i",[10,20,30,40,50])
# d=arr[::-1]
# print(d)





#Print the elements at even indexes.
# from array import array
# arr=array("i",[10,20,30,40,50])
# d=arr[0:5:2]
# print(d)




#Count the number of elements in an array.
# from array import array
# arr=array("i",[10,20,30,40,50])
# count=0
# for i in arr:
#     count+=1
# print(count)    


#Check whether an array is empty.
# from array import array
# arr=array("i",[10,20,30,40,50])
# if len(arr)==0:
#     print("element is not exit")
# else:
#     print("element is exit")    





#Check whether a given number exists in an array.
# from array import array
# arr=array("i",[10,20,30,40,50])
# d=30
# for i in arr:
#     if i==d:
#         found=True
#         break
# if found:
#     print("found")
# else:
#     print("not found")      







#Count how many times a number occurs in an array.
# from array import array

# arr = array("i", [10,20,30,40,10,20,10,40,10,20,30,10,40])

# for i in arr:
#     count = 0

#     for j in arr:
#         if i == j:
#             count += 1

#     print(i, "-", count)




# from array import array
# arr=array("i",[10,20,30,50,20,30,10,40,20,30,10,50,60,50,40])
# for i in set(arr):
#     count=0

#     for j in arr:
#         if i==j:
#             count+=1

#     print(i,"-",count)        



# from array import array

# arr = array("i", [10,20,30,50,20,30,10,40,20,30,10,50,60,50,40])

# for i in set(arr):
#     count = 0

#     for j in arr:
#         if i == j:
#             count += 1

#     print(i, "-", count)    





#Insert an element at the beginning of an array
# from array import array
# arr=array("i",[1,2,3,4,56])
# arr.insert(0,23)
# print(arr)





# #Insert an element at the end of an array.
# from array import array
# arr=array("i",[10,20,30,40,50,60,70])
# arr.append(54)
# print(arr)



#Remove an element from an array.
# from array import array
# arr=array("i" ,[10,20,30,40,50,6,70,80,90])
# arr.remove(20)
# print(arr)



#Remove the first element from an array.
# from array import array
# arr=array("i" ,[10,20,30,40,50,6,70,80,90])
# arr.pop(0)
# print(arr)






#Remove the last element from an array.
# from array import array
# arr=array("i" ,[10,20,30,40,50,6,70,80,90])
# arr.pop()
# print(arr)






#Copy one array into another array.
# from array import array
# arr=array("i",[10,20,30,40,50,60,70,80,90,100])
# f=array("i",arr)
# print(f)




#Concatenate two arrays.
# from array import array
# arr=array("i",[10,30,50,70])
# arr1=array("i",[20,40,60,80])
# arr.extend(arr1)
# print(arr)



#Find common elements between two arrays.
# from array import array 
# arr1=array("i",[10,30,50,70,90])
# arr2=array("i",[20,40,60,80,90])
# set1=set(arr1)
# set2=set(arr2)
# d=set1.intersection(set2)
# print(d)





# from array import array 
# arr1=array("i",[10,30,50,70,90])
# arr2=array("i",[20,40,60,80,90,30])
# for i in arr1:
#     if i in arr2:
#         print(i)




#Find elements present in the first array but not the second.
# from array import array 
# arr1=array("i",[10,30,50,70,90])
# arr2=array("i",[20,40,60,80,90,30])
# for i in arr1:
#     if i not in arr2:
#         print(i)




#Remove duplicate elements from an array.
# from array import array 
# arr1=array("i",[10,30,50,70,90,40,10,20,20,30,80,90,30])
# arr2=array("i",[])
# for i in arr1:
#     if i not in arr2:
#         arr2.append(i)



# print(arr2)      






#Count duplicate elements in an array
# from array import array
# arr=array("i",[10,20,30,10,50,20,40,30,50,60,40,70,90,80,70,70,80,90,50,60,30,10,40,50,60,30,20,30,50,40,80,70,90,20,50,30,40,70,60,40,10,20,50,70,90,40,50,60,40,50,80,90])
# for i in set(arr):
#     count=0
#     for j in arr:
#         if i==j:
#             count+=1
#     print(i,"-",count)        






# from array import array
# arr=array("i",[10,20,30,10,50,20,40,30,50,60,40,70,90,80,70,70,80,90,50,60,30,10,40,50,60,30,20,30,50,40,80,70,90,20,50,30,40,70,60,40,10,20,50,70,90,40,50,60,40,50,80,90])
# arr2=array("i",set(arr))
# s=sorted(arr2)
# print("second largest element is",arr[-2])




#Search for an element using a for loop.
# from array import array
# arr=array("i",[10,20,30,40,50,60,70,80,90,100])
# n=int(input("enter the no"))
# found=False
# for i in arr:
#     if i==n:
#         found=True
# if found:        
#     print("find the element")
# else:
#     print("not found")    




