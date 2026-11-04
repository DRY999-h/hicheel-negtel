# task 1
# # a = list(map(int , input("").split()))
# b = sum(a) 
# print(b)

# task 2
# a = list(map(int , input("").split()))
# b = sum(a)
# print(b)

# task 3
# a = int(input(""))
# b = a ** 3
# c = 6 * (a ** 2)
# print(b,c)

# task 4
# a,b = map(int , input("").split())
# c = a * b
# n = (a + b) * 2
# print(c,n)

# task 5
# a = int(input(""))
# y = 3 * a - 5
# print(y)

# task 6
# a = int(input(""))
# y = 4 * a ** 2 - 3 * a + 5
# print(y)

# task 7
# a = int(input(""))
# b = a % 10
# print(b)

# task 8
# a = int(input(""))
# b  = a // 10
# c = b % 10
# print(c)

# task 9
# a = int(input(""))
# b = a % 10
# c = a // 10
# n = b * c
# print(n)

# task 10
# a = int(input(""))
# b = a // 10
# n = a % 10
# t = b // 10
# p = b % 10
# v = n + t + p
# print(v)

# task 11
# a = int(input(""))
# b = a // 60
# n = a % 60
# print(b,n)

# task 12
# a = int(input(""))
# b = a // 60
# n = a % 60
# m = b // 60
# t = b % 60
# print(m,t,n)

# task 13
# a,b = map(int , input("").split())
# n = a * 60
# t = n + b
# print(t)

# task 14
# a,b,c = map(int , input("").split())
# n = a * 60 * 60
# t = b * 60
# p = n + t + c
# print(p)

# task 15
# a = int(input(""))
# b = a // 24
# n = a % 24
# print(b,n)

# task 16
# a,b = map(int , input("").split())
# n = a * 24
# m = n + b 
# print(m)

# task 17
# a = int(input(""))
# b = a // 12
# m = a % 12
# print(b,m)

# task 18
# a,b = map(int , input("").split())
# n = a * 12
# m = n + b
# print(m)

# task 19
# a,b = map(int , input("").split())
# if a > b:
#     print(a)
# else:
#     print(b)    

# task 20
# a,b = map(int , input("").split())
# if a < b:
#     print(a)
# else:
#     print(b)    

# task 21
# a,b,c = map(int , input("").split())
# if a < c or b < c:
#     print(c)
# elif a > b or a > b:
#     print(a)
# else:
#     print(b)        

# task 22
# a,b,c,d = map(int , input("").split())
# print(min(a,b,c,d))
# a = list(map(int , input("").split()))
# print(min(a))

# task 23
# a = list(map(int , input("").split()))
# total = 0
# for i in a:
#     if i >= 80:
#         total += i
# print(total)

# task 24
# a = list(map(int , input("").split()))
# total = 1
# for i in a:
#     if i < 5:
#         total *= i
# print(total)

#task25
# a = list(map(int,input().split()))
# t =1
# for i in range(len(a)):
#     if a[i] % 2 != 0:
#         t*=a[i]
# print(t)

#task26
# a = list(map(int,input().split()))
# t =0
# for i in range(len(a)):
#     if a[i] ==5:
#         t+=1
# print(t)

#task27
# a = list(map(int,input().split()))
# for i in range(len(a)):
#     if a[i] % 3 == 0:
#         print(a[i])

#task28
# a = list(map(int,input().split()))
# t = 0
# for i in range(len(a)):
#     if a[i] % 11 != 0:
#         t+=a[i]
#         print(t)

#task29
# a = int(input())
# if a >10:
#     print("yes")
# else:
#     print("no")

#task30
# a = int(input())
# if a <5:
#     print("yes")
# else:
#     print("no")

#task31
# for i in range(3):
#     n = int(input())
#     if n % 2 == 0:
#         print("yes")
#     else:
#         print("no")

#task32
#for i in range(1):
# print("IOI")

#task33
# for i in range(3):
#     print("IOI")

#task34
# n = int(input())
# for i in range(n):
#     print("IOI")

#task35
# n = int(input())
# s=0
# for i in range(1, n + 1):
#     s+=i
# print(s)

#task36
# n = int(input())
# fact= 1 
# i = 1
# while i <=n:
#     fact*=i
#     i+=1
# print(fact)

#task37
# n = int(input())
# s = 0
# i = 1
# while i <=100:
#     s +=n
#     i+=1
# print(s)

#task38
# a,b = map(int,input().split())
# s=0
# i=1
# while i <= a:
#     s+=b
#     i+=1
# print(s)

#task39
# n = int(input())
# print(2**n)

#task40
# a, n = map(int,input().split())
# print(a**n)

#task41
# a=int(input())
# if a>3:
#     print("tentssen")
# else:
#     print("tentseegv")

#task42
# a = int(input())
# if a==5:
#     print("onts")
# elif a == 4:
#     print("sain")
# elif a ==3:
#     print("dund")
# else:
#     print("muu")
       
#task43
# n = int(input())
# if n > 89:
#     print("A")
# elif n > 79:
#     print("B")
# elif n > 69:
#     print("C")
# elif n > 59:
#     print("D")
# else:
#     print("F")

#task44
# a = int(input())
# if 1 <=a<=7:
#     if 1 == a:
#         print("monday")
#     elif 2 == a:
#         print("tuesday")
#     elif 3 == a:
#         print("wednesday")
#     elif a == 4:
#         print("thursday")
#     elif a == 5:
#         print("friday")
#     elif a == 6:
#         print("saturday")
#     else:
#         print("sunday")

#task45
# n = int(input())
# if 1<=n<=12:
#     if 2<=n<=4:
#         print("sprint")
#     elif 5<=n<=7:
#         print("summer")
#     elif 8<=n<=10:
#         print("autumn")
#     else:
#         print("winter")

#task46
# a, b, c= map(int,input().split())
# if a+b>c and a+c>b and c+b>a:
#     print("yes")
# else:
#     print("no")

#task47
# n = int(input())
# for i in range(1, 11):
#     print(n, "*", i, "=", n*i)

#task48
# n,m = map(int, input().split())
# for i in range(1, m+1):
#     print(n, "**", i, "=", n**i)

#task49
# b, c, d = map(int,input().split())
# print(b*c-d)

#task50
# f , k = map(int,input().split())
# m = int(input())
# floor = (m-1) // k +1 
# door = (m-1) % k+1
# print(floor, door)

#task51
# f , k, m = map(int,input().split())
# n = int(input())
# floor = (n-1)//(f*m)+1
# door = (n-1)%(f*m)//m+1
# orts= (n-1)% m +1
# print(floor, door, orts)

#task52
# n = int(input())
# print (n * (n+1)//2)

# #task53
# n = int(input())
# print (n * (n+1)*(2*n+1)//6)

#task54
# n = int(input())
# print(((n+1)//2)**2)

#task55
# n = input()
# print(n[0])

#task56
# n= input()
# a= 0
# for i in n:
#     a += int(i)
# print(a)

#task57
# n= input()
# a= 0
# for i in n:
#    if int(i)%2==0:
#       a += int(i)
# print(a)

#task58
# n= input()
# a= 0
# for i in n:
#    if int(i)%2!=0:
#       a+=1
# print(a)

#task59
# n, m=input().split()
# a= n.count(m)
# print(a)

# task 60
# n = [4,6,3,2]
# print(max(n))

# task 61
# n = [9,6,4,9]   
# print(min(n))

# task 62
# s = input().split()
# r = s[::-1]
# res = int(r)
# print(res)

# task 63
# n = int(input())
# if str(n) == str(n) [::-1]:
#     print("Yes")
# else:
#     print("No")

# task 64
# n = int(input())
# if n ** 2 != 0:
#     print("Yes")
# else:
#     print("No")

# task 65
# n = int(input())
# while n != 0 and n % 3 == 0:
#     n = n// 3
# print(n)

# task 66
# n = int(input())
# i = 1
# while n% i == 0:
#     n = n // i
#     if n == 1:
#         break
#     i += 1
# if n ==1:
#     print(i)
# else:
#     print("No")

# task 67
# a, n = map(int, input().split())
# while n != 0:
#     a,n = n, a %n
# print(a)

# task 68
# a, b = map(int, input().split())
# if a == 0 or b == 0:
#     print(0)
# else:
#     x,y = a,b
#     while b != 0:
#         a,b = b, a% b
#     f = a
#     l = (x // f) * y
# print(l)

# task 69
# a, b = map(int, input().split())
# x, y = a, b
# while y != 0:
#     x, y = y, x % y
# g = x
# print(f"{a // g}/{b // g}")

# task 70
# n = int(input())
# for i in range(n):
#     print(n, end="")
# print()  

# task 71
# n = int(input())
# for n in range(n):
#     print(n, end=" ")
# print()  

# task 72
# n = int(input())
# for i in range(9, n -1, -1):
#     print(i)

# task 73
# n = int(input())
# for i in range(n):
#     for j in range(1, n + 1):
#         print(j, end="")
# print()

# task 74
# n = int(input())
# row = " ".join(map(str, range(n, 0, -1)))
# for n in range(n):
#     print(row)

# task 75
# n = int(input())
# for i in range(n, 0, -1):
#     row = " ".join(map(str, range(1, i + 1)))
#     print(row)

# task 76
# n = int(input())
# for i in range(1, n + 1):
#     row = " ".join(map(str, range(n, n - i, -1)))
#     print(row)

# task 77
# n = int(input())
# for i in range(n, 0, -1):
#     row = " ".join(map(str, range(i, 0, -1)))
#     print(row)

# task 78
# k = int(input())
# a = (k + 3) * (k + 2) * (k + 1) // 6
# print(a)

# task 79
# a,b,c = map(int, input().split())
# if a * a + b*b == c*c:
#     print("Right")
# elif a*a + b *b < c*c:
#     print("Obsute")
# else:
#     print("Acute")

# task 80
# a,b, c = map(int, input().split())
# max_val = a
# if b >max_val :
#     max_val = b
# elif c > max_val :
#     max_val = c
# else:
#     pass
# lcm = max_val
# while True:
#     if lcm % a == 0:
#         if lcm % b == 0:
#             if lcm % c == 0:
#                 print(lcm)
#                 break
#             else:
#                 lcm += max_val
#         else:
#             lcm += max_val
#     else:
#         lcm += max_val

# task 81
# a,b = map(int, input().split())
# while a > 0:
#     if b > 0:
#         if a >= b:
#             side = b
#             count = a // b
#             print(side,count)
#             a = a % b
#         else:
#             side = a
#             count = b // a
#             print(side, count)
#             b = b % a
#     else:
#         break

# task 82
# n = int(input())
# if n > 0 :
#     new = n * 10 + 1
#     an = new * new
#     print(an)
# else:
#     print()

# task 83
# a, b = map(float, input().split())
# target = a * a + b * b
# c = target / 2.0
# while True:
#     diff = c * c - target
#     if diff < 0:
#         diff = -diff
#     else:
#         pass
#     if diff < 0.000001:
#         break
#     else:
#         c = 0.5 * (c + target / c)
# print(c)

# task 84
# a, b, c = map(float, input().split())
# p = (a + b + c) / 2
# S = (p * (p - a) * (p - b) * (p - c)) ** 0.5
# print(S)

# task 85
# L = float(input())
# PI = 3.141592
# S = (L ** 2) / (4 * PI)
# print(S)

# task 86
# x1, x2 = map(int, input().split())
# dist1 = ((x1 - x2) ** 2) ** 0.5
# x1_2d, y1_2d, x2_2d, y2_2d = map(int, input().split())
# dist2 = ((x1_2d - x2_2d) ** 2 + (y1_2d - y2_2d) ** 2) ** 0.5
# x1_3d, y1_3d, z1_3d, x2_3d, y2_3d, z2_3d = map(int, input().split())
# dist3 = ((x1_3d - x2_3d) ** 2 + (y1_3d - y2_3d) ** 2 + (z1_3d - z2_3d) ** 2) ** 0.5
# print(dist1)
# print(dist2)
# print(dist3)

# task 87
# a, b = map(float, input().split())
# arithmetic_mean = (a + b) /
# geometric_mean = (a * b) ** 0.5
# print(arithmetic_mean, geometric_mean)

# task 88
# n = int(input())
# total_sum = (n * (n + 1) // 2) ** 2
# print(total_sum)

# task 89
# r = float(input())
# PI = 3.141592
# area = PI * (r ** 2)
# circumference = 2 * PI * r
# print(area, circumference)

# task 90
# n = int(input())
# total_sum = 0
# for i in range(n):
#     num = int(input())
#     total_sum += num
# print(total_sum)

# task 91
# n = int(input())
# total_sum = 0
# count = 0
# while count < n:
#     element = int(input()) 
#     if element > 0:
#         total_sum += element 
#     count += 1
# print(total_sum)

# task 92
# n = int(input()) 
# bad_grades_count = 0  
# for _ in range(n):
#     score = int(input())  
#     if score < 60:
#         bad_grades_count += 1 
# print(bad_grades_count)  

# task 93
# n = int(input())
# odd_count = 0     
# even_count = 0   
# for _ in range(n):
#     num = int(input())  
#     if num % 2 != 0:
#         odd_count += 1  
#     else:
#         even_count += 1 
# if odd_count > even_count:
#     print("YES")
# else:
#     print("NO")

# task 94
# n = int(input())
# a = list(map(int, input().split()))
# print(max(a))

# task 95
# n = int(input())
# a = list(map(int, input().split()))
# print(min(a))

# task 96
# n = int(input())
# elements = list(map(int, input().split()))
# target = int(input())
# count = elements.count(target)
# print(target, count)

# task 97
# n = int(input())
# elements = list(map(int, input().split()))
# max_value = max(elements)
# max_index = elements.index(max_value) + 1
# print(max_value, max_index)

# task 98
# n = int(input())
# a = list(map(int, input().split()))
# max_v= max(a)
# count = a.count(max_v)
# print(max_v, count)

# task 99 
# n = int(input())
# elements = list(map(int, input().split()))
# target = int(input())
# found = False
# for x in elements:
#     if x == target:
#         found = True
#         break  
# if found:
#     print("YES")
# else:
#     print("NO")

# task 100
# n = int(input())
# factorial = 1
# for i in range(1, n + 1):
#     factorial *= i  
#     print(i , "!=", factorial )