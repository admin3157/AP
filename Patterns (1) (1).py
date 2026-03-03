"""
A
A B
A B C
A B C D
A B C D E
"""
# n = 5
# for i in range(n):
#     for j in range(i+1):
#         print(chr(65+j), end=" ")
#     print()


"""
1 2 3 4 5
2 1 2 3 4
3 2 1 2 3
4 3 2 1 2
5 4 3 2 1
"""
# n = 5
# for i in range(1, n+1):
#     for j in range(1, n+1):
#         print(abs(i-j)+1, end=" ")
#     print()


"""
*********
 *******
  *****
   ***
    *
"""
# n = 5
# for i in range(n):
#     print(" "*i + "*"*(2*(n-i)-1))


"""
    *
   ***
  *****
 *******
*********
"""
# n = 5
# for i in range(n):
#     print(" "*(n-i-1) + "*"*(2*i+1))


"""
1
12
123
1234
12345
"""
# n = 5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()


"""
5
54
543
5432
54321
"""
# n = 5
# for i in range(n):
#     for j in range(n, n-i-1, -1):
#         print(j,end="")
#     print()


"""
1
22
333
4444
55555
"""
# n = 5
# for i in range(1,n+1):
#     print(str(i)*i)


"""
1 3 5 7 9
1 3 5 7
1 3 5
1 3
1
"""
# n = 5
# for i in range(n,0,-1):
#     for j in range(i):
#         print(2*j+1,end=" ")
#     print()


"""
*
**
***
****
*****
"""
# n = 5
# for i in range(1,n+1):
#     print("*"*i)


"""
*****
****
***
**
*
"""
# n = 5
# for i in range(n,0,-1):
#     print("*"*i)


"""
    *
   ***
  *****
   ***
    *
"""
# n = 3
# for i in range(n):
#     print(" "*(n-i-1)+"*"*(2*i+1))
# for i in range(n-2,-1,-1):
#     print(" "*(n-i-1)+"*"*(2*i+1))

"""
*   *
 * *
  *
 * *
*   *
"""

# n = 5
# for i in range(n):
#     for j in range(n):
#         if i==j or i+j==n-1:
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()