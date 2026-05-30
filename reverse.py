# num=int(input("Enter a number:"))
# rev=0
# while (num!=0):
#     rem=num%10
#     rev=rev*10+rem
#     num=num//10
#     print("remis:",rem)
#     print("revis:",rev)
#     print("numis:",num)
# print("reversed number is:",rev)

# palindrome
# def is_palindrome(s):
#     if s==s[::-1]:
#         print(f"the {s} is palindrome")
#     else:
#         print(f"the {s} is not palindrome")
# str=is_palindrome('dad')
# str=is_palindrome('varshi')


# def is_palindrome(s):
#     result = s == s[::-1]
#     if result:
#         print(f"'{s}' is a palindrome")
#     else:
#         print(f"'{s}' is not a palindrome")
#     return result

# is_palindrome('mom')
# is_palindrome('varshi')


# print("Hi \"python\"")

# def fib(n):
#     a,b=0,1
#     for i in range(n):
#         print(a,end=" ")
#         a,b=b,a+b
# fib(10)

# n=int(input("enter a number"))
# a,b=0,1
# while a<=n:
#     print(a,end=" ")
#     a,b=b,a+b


#variable is a name that acts as acontainer used for storing data values in a memory
# num = int(input("Enter a number: "))

# if num > 1:
#     for i in range(2, num):
#         if num % i == 0:
#             print(num, "is NOT a prime number")
#             break
#     else:
#         print(num, "is a prime number")
# else:
#     print(num, "is NOT a prime number")


a=45
print(a.bit_lenght())