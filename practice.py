# password
# import random
# def psw():
#     n=int(input("enter psw number"))
#     character='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
#     return''.join(random.choice(character)for i in range(n))
# print(psw())

# lcm

# x=int(input("enter any number"))
# y=int(input("enter any number"))

# z=max(x,y)
# while True:
#     if (z%x==0 and z%y==0):
#         break
#     z=z+1
# print(z)    


# leep year

# year=int(input("enter any year"))
# if (year%4==0 and year%100 !=0) or(year%400==0 and year%100==0):
#     print('leep year')
# else:
#     print('not a leep year')    


# factoriyal
# n=int(input("enter any number"))

# fact=1
# i=1
# while i<=n:
#     fact=fact*i
#     print(fact)
#     i=i+1

# anagram
# x=input("enter any string")
# y=input("enter any string")

# str1=sorted(x)
# str2=sorted(y)
# if str1==str2:
#     print("anagram")

# else:
#     print('not a anagra')    


# swapping
# x=int(input("enter any number"))
# y=int(input("enter any second number"))

# tmp=x
# x=y
# y=tmp
# print('first number is : ',x)
# print('second number is :',y)


# # table print 
# start=int(input("enter any number"))
# end=int(input("enter any number"))

# for num in range(start,end+1):
#     print(f"Table of {num}")
#     for i in range(1,11):
#         print(f"{num}X{i} ={num*i}")


# sum
# start=int(input("enter any number"))
# end=int(input("enter any number"))
# sum=0
# for i in range(start,end+1):
#     sum=sum+i
#     print(sum)


# pattern
# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print('*'*i)
#     i=i+1

# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print(' '*(n-i)+'*'*i)
#     i=i+1




# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print(' '*(n-i)+' *'*i)
#     i=i+1

# reverse pattern

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print('*'*i)
#     i=i-1

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+'*'*i)
#     i=i-1


# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+' *'*i)
#     i=i-1

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' *'*(n-i)+' *'*i)
#     i=i-1

#  Example 1: Write a program to display n natural numbers. (In Horizontal-)
# n=int(input("enter any number"))
# for i in range(1,n+1):
#     print(i,end=",")


#  example :Write a program to find how many vowels and consonants are present in strings.
# text=input('enter any name')
# vowels="aeiou"
# vowels_count=0
# consonent_count=0

# for ch in text:

#     if ch.isalpha():
#         if ch in vowels:
#             vowels_count+=1

#         else:
#             consonent_count+=1

# print("total vowels=", vowels_count)        
# print("total consonent=" , consonent_count)        

# pallindrom

# x=input("enter any value")

# if x==x[::-1]:
#     print("pallindrom")
# else:
#      print("not a pallindrom")  
     
 
#  x=input("enter any number")
#  l=len(x)
#  z=''
#  for i in range(l-1,-1,-1):
#       z=z+x[i]
#  if x==z:
#      print("pallindrom")
#  else:
#      print("not a palli")    