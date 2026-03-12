#etrafli in python
# 149
# a = [3,4,5,6,7,8,2,9,1,12]
# b = len(a)
# s = 0
# for i in range(len(a)):
#      s += a[i]
# k = s / b 
# c = []
# print(k)
# for i in range(b):
#      if a[i] > k:
#           c.append(a[i])
# print(c , end='')

#150
#1-ci 
#  n = list(input())
# n.reverse()
# print("".join(n))
#2-ci 
# n = input()
# print(n[::-1])

#154
# n = input()
# for i in n:
#     if i != '4' and i != '7':
#         print(i, end="")

#155
# a = input()
# b = '0123456789'
# c = ""
# for i in range(len(a)):
#     if a[i] != b:
#         c += str(i)
#     else:
#         c += a[i]
# print(c)

#158
# n = input()
# s = 0
# b = '0123456789'
# for i in n:
#     if b.count(i) > 0:
#         s += int(i)
# print(s)

#159
# n = str(int(input()))
# b = []
# for i in n:
#     b.append(int(i))
# c = min(b) + max(b)
# if c % 2 == 0:
#     print("Cüt")
# else:
#     print("Tək")
#160
# s = input()
# a = 0
# b = 0
# for i in s:
#     if i == 'a':
#         b += 1
#         if b > a:
#             a = b
#     else:
#         b = 0
# print(a)

#161
# n ='0123456789'
# a = input()
# b = list(a)
# c = []
# for i in n:
#     if a.count(i) == 0:
#         c.append(i)
# print(c, len(c))

#164
# a = [123, 4532, 3431, 2345, 67864]
# b = []

# for i in a:
#     c = int(str(i)[::-1])
#     b.append(c)
# print(c)

#165
# a = input().split()
# b = []
# for i in a:
#     c = i.count("a")
#     b.appent(c)
# print(b)

#166
# n = str(int(input()))
# b = list(n)
# s = 0
# for i in n:
#     s += int(i)
# print(s)

# #171
# a = input().split()
# b = []
# for i in a:
#     b.append(a.count(i))
# m=max(b)
# for i in a:
#     if a.count(i)==m:
#         c= i
# print(c)
# n =  list(str(int(input())))

    