'''
1. Print Numbers from 1 to N (Using for loop)
Problem: Write a program to print numbers from 1 to N using a for loop.
● Input: An integer N
● Output: Numbers from 1 to N.

N = int(input())
for i in range(1,N+1):
    print(i)'''
    
'''2. Print Even Numbers from 1 to N (Using for loop)
Problem: Write a program to print all even numbers from 1 to N using a for loop.
● Input: An integer N
● Output: Even numbers from 1 to N.2. Print Even Numbers from 1 to N (Using for loop)
Problem: Write a program to print all even numbers from 1 to N using a for loop.
● Input: An integer N
● Output: Even numbers from 1 to N

N = int(input())
for i in range(1,N+1):
    if i % 2 == 0:
        print(i)'''

'''3. Sum of Numbers from 1 to N (Using for loop)
Problem: Write a program to find the sum of numbers from 1 to N using a for loop.
● Input: An integer N
● Output: Sum of numbers from 1 to N.

N =  int(input())
sum = 0
for i in range(1,N+1):
    sum = sum + i
    print(sum)'''

'''4. Print Odd Numbers from 1 to N (Using for loop)
Problem: Write a program to print all odd numbers from 1 to N using a for loop.
● Input: An integer N
● Output: Odd numbers from 1 to N.

N =  int(input())
for i in range(1,N+1):
    if i % 2 == 1:
        print(i)'''

'''5. Find Factorial of a Number (Using for loop)

Problem: Write a program to find the factorial of a number using a for loop.
● Input: An integer N
● Output: Factorial of N.

N =  int(input())
fact = 1
for i in range(N,0,-1):
    fact = fact*i
    print(fact)'''
    
