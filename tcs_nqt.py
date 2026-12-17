# #Check whether a number is even or odd
# i = int(input("enter the no"))
# if i%2==0:
#     print("it is even no")
# else:
#     print("it is odd no")    







# Find the largest of three numbers
# Output: 25
# a=int(input("enter the 1st no :"))
# b=int(input("enter the 2nd no :"))
# c=int(input("enter the 3rd no :"))
# if a>b and a>c:
#     print("a is grater",a)
# elif b>a and b>c:
#     print("b is grater",b)
# else:
#     print("c is grater",c)        









# #Check whether a number is prime
# n=int(input("enter the no : "))
# count=0
# i=1
# while i<=n:
#     if n%i==0:
#         count+=1
#     i+=1
# if count==0:
#     print(" it is prime no ")
# else:
#     print("it is not prime no")            










#Find the factorial of a number
# n=int(input("enter the factrial no"))
# factorial=1
# while n>1:
#     factorial*=n
#     n-=1
# print(factorial)    









#Print the Fibonacci series
# li=[0,1,]
# first_no=0
# second_no=1
# n=int(input("enter the no what you want fibonacci series"))
# while n>0:
#     third_no=first_no+second_no
#     li.append(third_no)
#     first_no=second_no
#     second_no=third_no
#     n-=1
# print(li)    










#Reverse a number
# n=int(input("enter thr no"))
# p=n
# rev=0
# while n>0:
#     dig=n%10
#     rev=rev*10+dig
#     n=n//10
# print(rev)    









#Check whether a number is a palindrome
# n=int(input("enter the no"))
# li=[]
# for i in range(1,n):
#     p=i
#     rev=0
#     while p>0:
#         dig=p%10
#         rev=rev*10+dig
#         p=p//10
#     if i==rev:
#         li.append(i)
# print(li)            






# #Find the sum of digits
# n=int(input("enter the no"))
# sum=0

# while n>0:
#     dig=n%10
#     sum+=dig
#     n=n//10
# print(sum)    








#Check for an Armstrong number

# n=int(input("enter the no"))
# p=n
# ams=0
# while n>0:
#     dig=n%10
#     ams=dig*3+ams
#     n=n//10
# if p==ams:
#     print("it is amstrong")    
# else:
#     print("i is not amstrong")    






# Find the GCD of two numbers
# Find the LCM of two numbers
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------






#Check whether a number is positive, negative, or zero
# n=int(input("tnter the no"))
# if n<0:
#     print("it is negative no",n)
# elif n==0:
#     print("it is zero",n)    
# else:
#     print("it is positive no",n)










# #Count the digits in a number
# n=int(input("input the no"))
# li=[]
# count=0
# while n>0:
#     i=int(input("enter the no"))
#     li.append(i)
#     count+=1
#     n-=1
# print(count)
# print(li)    









# #Find the power of a number
# n=int(input("enter the no"))
# m=n**5
# print(m)





#Check whether a year is a leap year
# year=int(input("enter the year"))
# if year%400==0 or (year%4==0 and year%100!=0):
#     print("leap year")

# else:
#     print(" not leap year ")    





#Reverse a string
# n="education"
# print(n[::-1])




#Count vowels in a string
# n="education"
# count=0
# for i in n:
#     if i in "aeiouAEIOU":
#         count+=1
# print(count)    




# s1 = input("Enter first string: ")
# s2 = input("Enter second string: ")
# print(sorted(s1))
# print(sorted(s2))

# if sorted(s1) == sorted(s2):
#     print("Anagram")
# else:
#     print("Not Anagram")




# # Remove duplicate characters      #programming
# n="programming"
# result=" "

# for i in n:
#     if i not in result:
#         result+=i
# print(result)        




#. Count words in a sentence
# n="good morning everyone i am good"
# count=0
# for i in n.split():
#     count+=1
# print(count)




#Find the longest word
# n="good morning everyone i am good"
# s=n.split()
# lon=""
# for i in s:
#     if len(i)>len(lon):
#         lon=i

# print(lon)



# n="good morning everyone i am good"
# s=n.split()
# lon=(max(s,key=len))
# print(lon)



#Convert a string to uppercase
# n="hello python"
# s=n.upper()
# print(s)




# Convert uppercase to lowercase
# n="HELLO PYTHON"
# s=n.lower()
# print(s)







#Count uppercase and lowercase letters
# n=(input("enter the string"))
# upper=0
# lower=0
# for i in n:
#     if i.isupper():
#         upper+=1
#     elif i.islower():
#         lower+=1
# print("upper is",upper) 
# print("lower is",lower)           



#Replace spaces with hyphens
# n=input("enter the string")
# n=n.replace(" ","_")
# print(n)




# Find the largest element
# from array import array
# arr=array("i",[10,20,30,40,50,60,70,80,90])
# longest=0
# for i in arr:
#     if i>longest:
#         longest=i
# print(longest)   





#Find the second-largest distinct element
# from array import array
# arr=array("i",[30,50,60,20,80,90,40,10,70])
# s=sorted(set(arr))
# if len(s)>=2:
#     print("second largest element is :",s[-2])
# else:
#     print("second element is not found")    




#Find the second-largest distinct element

# from array import array
# arr=array("i",[30,50,60,20,80,90,40,10,70])
# sum=0
# for i in arr:
#     sum+=i

# print(sum)



# #Find the average of an array
# from array import array
# arr=array("i",[30,50,60,20,80,90,40,10,70])
# sum=0
# n=len(arr)
# for i in arr:
#     sum+=i
# avg=sum//n
# print(avg)    






#Reverse an array
# from array import array
# arr=array("i",[30,50,60,20,80,90,40,10,70])
# print(arr[::-1])
# arr.reverse()
# print(arr)



#Sort an array in ascending order
# from array import array
# arr=array("i",[30,50,60,20,80,90,40,10,70])
# a=sorted(set(arr))
# print(a)
# print(a[::-1])






#Remove duplicate elements
# li=[30,50,60,20,80,90,40,10,70,10,20,50,60,80,70,90,30,60,40,50]
# li1=[]
# for i in li:
#     if i not in li1:
#         li1.append(i)


# print(li1)        



#Find common elements in two arrays
# from array import array
# arr1=array("i",[30,60,20,80,90,40,10])
# arr2=array("i",[50,60,80,90,40,10,70])
# li3=array("i",[])
# for i in arr1:
#     for j in arr2:
#         if i==j:
#             li3.append(j)
# print(li3)            










#Merge two arrays
# from array import array
# arr1=array("i",[30,60,20,80,90,40,10])
# arr2=array("i",[50,60,80,90,40,10,70])
# li=arr1+arr2
# print(li)






# ##Count elements greater than a given number      
# i=int(input("enter the no"))                                                              
# from array import array                     
# arr1=array("i",[30,60,20,80,90,40,10])        
# arr1=array("i",[ ])  
# count=0                    
# for i in arr1:                             
#     if   





# n=int(input("enter the no"))
# li=[1,2,3,4,5,6,7,8,9]
# count=0
# for i in li:
#     for j in li:
#         if i+j==n:
#             print(f"no is:{i}X{j}={n} ")
#             count+=1
# print(count)            


# h=int(input("enter the no"))
# li=[]
# while h>0:
#     g=int(input("enter item"))
#     li.append(g)
#     h-=1
# print(li)
# s=int(input("what you search"))
# for i in li:
#     for j in li:
#         if s==i*j:
#             print(f" i is {i} and j is {j}")



#___________________________________________________________________________________________________________________________________________________



# def bikram(a):

# a=int(input("enter the no"))
# # l=len(a)
# s=a
# rev=0
# while a>0:
#     dig=a%10
#     rev=rev*10+dig
#     a=a//10
    
# print(rev)    
    
    
# def bikram(a):
#     s=a
#     r=0
#     while a>0:
#         dig=a%10
#         r=r*10+dig
#         a=a//10
#     if s==r:
#         return print(f" it is palindrome")
#     else:
#         return print(f" it is not a palindrome") 
    
# g=787
# bikram(g)

       
       
       
# i=int(input("enter the no"))
# fact=1
# for i in range(1,i+1):
#     fact=fact*i
# print (fact)    
           





# o=int(input("enetr the no"))
# d=o
# count=0
# for i in range(1,d+1):
#     if o%i==0:
#         count+=1
        
# if count==2:
#     print("it is a prime no")
# else:
#     print("it is a not prime no")            




    
    
# i=int(input("input enter the no"))
# p=i
# ams=0

# while i>0:
#     dig=i%10
#     ams=dig**3+ams
#     i=i//10
    
# if p==ams:
#     print("it is amstrong no")
# else:
#     print("it is not amstrong no")        
    
                            
                            
    
     











