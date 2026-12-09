'''#Write a program that asks the user for a weight in kilograms and converts it to pounds. There are 2.2 pounds in a kilogram.
a = float(input("enter weight in kilogram:"))
one_pound_per_kg = 2.2
pounds = one_pound_per_kg * a
print(round(pounds,2),"pounds")

#Write a program that asks the user to enter three numbers (use three separate input statements). Create variables called total and average that hold the sum and average of the three numbers and print out the values of total and average.

a = int(input("enter a value:"))
b = int(input("enter b value:"))
c = int(input("enter c value:"))
total = a+b+c
average = float(total/3)
print(total)
print(average)

#Write a program that uses a for loop to print the numbers 8, 11, 14, 17, 20, . . . , 83, 86, 89.
for i in range(8,90,3):
    print(i)

#Write a program that asks the user for their name and how many times to print it. The program should print out the user’s name the specified number of times
a = input("enter name:")
b = int(input("enter how many times:"))
print(a*b)

#Use a nested for loop to print a triangle like the one below. Allow the user to specify how high the triangle should be.
   *
   **
   ***
   ****
   *****'''

'''n = int(input("enter value:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print('*',end = " ")
    print()'''
           
'''Q8.Write a program for Maximum of two numbers in Python
Q9.Write a program for Python program maximum of three
Q10.Write a program for Python program maximum of three using list
Q11.Write a Python program maximum of three using max function
Q12.Write a Python Program to Check Whether a Character is Vowel or Consonant

#Write a program for Maximum of two numbers in Python
a = int(input("enter a value:"))
b = int(input("enter b value:"))
if a>b:
  print(a,"is maximum number")
else:
    print(b,"is maximum number")

#Write a program for Python program maximum of three
a = int(input("enter a value:"))
b = int(input("enter b value:"))
c = int(input("enter c value:"))
if a>b and a>c:
    print(a,"is maximum of three numbers")
elif b>a and b>c:
    print(b,"is maximum of three numbers")
else:
    print(c,"is maximum of three numbers")

#Write a program for Python program maximum of three using list
a = list(map(int, input("Enter three numbers: ").split()))
if a[0]>=a[1] and a[0]>=a[2]:
    print(a[0],"= a[0] is maximum of three numbers")
elif a[1]>=a[0] and a[1]>=a[2]:
    print(a[1],"= a[1] is maximum of three numbers")
else:
    print(a[2],"= a[2] is maximum of three numbers")

#Write a Python program maximum of three using max function
a = int(input("enter a value:"))
b = int(input("enter b value:"))
c = int(input("enter c value:"))
m = max(a,b,c)
if a == m:
     print(a,"is maximum of three numbers")
elif b == m:
    print(b,"is maximum of three numbers")
else:
    print(c,"is maximum of three numbers")

#Write a Python Program to Check Whether a Character is Vowel or Consonant
a = input("enter a value:")
if a in ("aeiouAEIOU"):
    print(a,"is vowel")
else:
    print(a,"is consonant")


#Write a program that asks the user for two numbers and prints Close if the numbers are within .001 of each other and Not close otherwise.
a = float(input("enter a value:"))
b = float(input("enter b value:"))
if abs(a-b) <= 0.001 or abs(b-a) <= 0.001:
    print("a and b are close",a,b,a-b)
else:
    print("a and b are not close",a,b,a-b)


#Write a program that asks the user to enter a word and prints out whether that word contains any vowels.
a = input("Enter a word: ")
if any(ch in "AEIOUaeiou" for ch in a):
    print("Word contains vowels")
else:
    print("Word does not contain vowels")

#Write a program that asks the user to enter two strings of the same length. The program should then check
  #  to see if the strings are of the same length. If they are not, the program should print an appropriate message and exit.
   # If they are of the same length, the program should alternate the characters of the two strings. For example, if the user
   # enters abcde and ABCDE the program should print out AaBbCcDdEe.
print("length of characters of words should be same")
a = input("enter word:")
b = input("enter word2:")
result = ""
if len(a)!= len(b):
    print("length of charcters of two words are not same")
else:
   for i in range(len(a)):
       result += b[i]
       result += a[i]
print(result)'''

'''12) Write a program that generates a list of 20 number
(a) Print the list.
(b) Print the average of the elements in the list.
(c) Print the largest and smallest values in the list.
(d) Print the second largest and second smallest entries in the list
(e) Print how many even numbers are in the list.
total = 0
a = []
for i in range(1,21):
    a.append(i)
print(a)
print(max(a))
print(min(a))
print(sum(a)/len(a))  
s = sorted(a)
print(s[-2],s[1])
count = 0
for x in a:
    if x % 2 == 0:
        count += 1
print("Even numbers:", count)'''


'''Q20.Python Program to check character is Lowercase or not using ASCII Values
s = input("enter charcter:")
if 97<=ord(s)<=122:
    print("lower")
else:
    print("not lower")


Q24.Python program to print numbers from 1 to 10 using While loop

n = 0
while n<=10:
    print(n)
    n+=1

Q25.Write a program to Print prime numbers between 1 and 100

n = 100

num = 2
while num <= n:
    i = 2
    prime = True
    while i * i <= num:
        if num % i == 0:
            prime = False
            break
        i += 1
    if prime:
        print(num, end=" ")
    num += 1


Write a program to print first 10 even numbers using while loop in Python 
n = 0
c = 0
while c<10:
    if n%2 == 0:
        print(n)
        c+=1
    n+=1
    
Write a program to print first 10 even numbers using while loop in Python Without if statement

n = 0
while n<20:
    print(n)
    n+=2
n = 0
c = 0
while c<10:
    print(n)
    c+=1
    n+=2

Write a While Loop program in Python to print table of multiples of a given number

n = int(input())
c = 0
while c<12:
    c+=1
    print(f'{n}x{c}={n*c}')


Q30.Write a program for Numbers divisible by 5 in a given range from 1

n = int(input())
a = 0
while a<=n:
    if a%5==0:
        print(a)
    a+=1
    
Q31.Write a program to Count Vowels in a given string using While Loop

n = input()
c = 0
i = 0
while i<len(n):
    if n[i] in ("aeiouAEIOU"):
        c+=1
    i +=1
print(c)

Write a program to Check if a string is Palindrome
n = input()
r = ""
i = len(n) - 1
while i >= 0:
    r += n[i]
    i -= 1

if n == r:
    print("Palindrome")
else:
    print("Not palindrome")

Q33.Write a program to Print Fibonacci series for a number

n = int(input())
a,b = 0,1
while n>=0:
    a,b=b,a+b
    print(a,end=" ")
    n-=1

Q34.Write a program to Print Reverse of a string
n = input()
r = ""
i = len(n)-1
while i>=0:
    r+=n[i]
    i-=1
print(r)   
    
Q35.Write a program to Print Sum of Squares    

n = int(input("enter number:"))
rem = 0
sum = 0
while n>0:
    rem = n%10
    sum = rem*rem+sum
    n = n//10
print(sum)
    
Q36.Write a program for Natural Numbers Program using While Loop 

n = int(input())
i = 0
while n>=0:
    if i>0:
        print(i)
    i+=1
    n-=1

Q37.Python Program To Print Numbers From 1 to 10 Using For Loop
for i in range(1,11):
    print(i,end= " ")


Q38.Print the first 10 natural numbers using for loop.

for i in range(1,11):
    print(i,end= " ")


Python program to print all the even numbers within the given range.
n = int(input("enter number:"))
for i in range(0,n+1,2):
    print(i,end=" ")

Q40.Python program to calculate the sum of all numbers from 1 to a given number.

n = int(input("enter number:"))
sum = 0
for i in range(1,n+1):
    sum+=i
print(sum)


Q41.Python program to calculate the sum of all the odd numbers within the given range.

n = int(input("enter number:"))
sum = 0
for i in range(1,n+1,2):
    sum+=i
print(sum)

Q42.Python program to print a multiplication table of a given number

n = int(input("enter number:"))
for i in range(1,13):
    print(f'{n}*{i}={n*i}')
    
Python program to display numbers from a list using a for loop
n = list(input("enter numbers:").split())
for i in n:
    print(i,end=" ")


Q44.Python program to count the total number of digits in a number.

n = int(input("enter number:"))
count = 0
for i in str(abs(n)):
    count += 1
print(count)

Q45.Python program to check if the given string is a palindrome.

n = int(input("enter number:"))
ori = n
rem = 0
rev = 0
for i in range(len(str(n))):
    rem = n%10
    rev = rev*10+rem
    n = n//10
if ori == rev:
    print("palindrome")
else:
    print("not palindrome")


Python program that accepts a word from the user and reverses it.

n = input("enter word:")
r = ""
for i in n[::-1]:
    r+=i
print(r)

Q47.Python program to check if a given number is an Armstrong number

n = int(input("enter number:"))
ori = n
rem = 0
rev = 0
for i in range(len(str(n))):
    rem = n%10
    rev += rem**3
    n = n//10
if ori == rev:
    print("armstrong number")
else:
    print("not armstrong number")

.Python program to count the number of even and odd numbers from a series of numbers
n = int(input())
c = 0
d = 0
for i in range(1,n+1):
    if i%2==0:
        c+=1
    else:
        d+=1
print("odd numbers:",d)
print("even numbers:",c)

Q49.Python program to display all numbers within a range except the prime numbers.
s = int(input("enter start: "))
a = int(input("enter end: "))

for num in range(s, a + 1):
    if num < 2:
        print(num, end=" ")
    else:
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                print(num, end=" ") 
                break
    
            
start = int(input("enter start: "))
end = int(input("enter end: "))

for num in range(start, end + 1):
    is_prime = True
    if num < 2:
        is_prime = False
    else:
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
    if not is_prime:
        print(num, end=" ")

Q50.Python program to get the Fibonacci series between 0 to 50.
a,b = 0,1
for i in range(0,51):
    a,b = b,a+b
    if a >=50:
        break
    print(a,end = " ")

Q51.Python program to find the factorial of a given number
    
n = int(input("enter number:"))
fact = n
for i in range(1,n):
        fact = fact*i
print(fact)

Q52.Python program that accepts a string and calculates the number of digits and letters.
num = 0
alp = 0
n = input("enter value:")
for i in n:
    if i.isdigit():
       num+=1
    elif i.isalpha():
        alp+=1
print(num,"num")
print(alp,"alp")

Q53.Write a Python program that iterates the integers from 1 to 25.

for i in range(1,26):
    print(i)

Q54.Python program to check the validity of password input by users.

p = input("enter password: ")

lower = upper = digit = special = 0

if len(p) < 6 or len(p) > 16:
    print("invalid password: length must be 6 to 16")
else:
    for ch in p:
        if ch.islower():
            lower += 1
        elif ch.isupper():
            upper += 1
        elif ch.isdigit():
            digit += 1
        elif ch in "$#@":
            special += 1

    if lower >= 1 and upper >= 1 and digit >= 1 and special >= 1:
        print("valid password")
    else:
        print("invalid password")
        print(lower,"lower")
        print(upper,"upper")
        print(digit,"digit")
        print(special,"special")


Q55.Python program to convert the month name to a number of days.

months = ["january", "february", "march", "april", "may", "june",
          "july", "august", "september", "october", "november", "december"]
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

month = input("enter month name: ").lower()

for i in range(12):
    if months[i] == month:
        print(month.capitalize(), "has", days[i], "days")
        break
else:
    print("invalid month name")       
Q56.Write a program for break statement

n = int(input("enter number:"))
for i in range(1,n+1):
    if i == 12:
        break
    print(i)

Q57. Write a program for Continue statement 

n = int(input("enter number:"))
for i in range(1,n+1):
    if i == 12:
        continue
    print(i)

Q63. Write a program for Add Two Numbers


number = [10,20]
if 10 in number:
    print(10+20)

Q64. Write a program for Adding Two Numbers With User Input
a = input("enter a value:")
b = input("enter b value:")
if str(a) in "0123456789" and str(b) in "0123456789":
    print(int(a)+int(b))

Write a Python program to subtract two numbers

a = input("enter a value:")
b = input("enter b value:")
if str(a) in "0123456789" and str(b) in "0123456789":
    print(int(a)-int(b))

 Q66.Python program to subtract two numbers using functions
def sub(a,b):
    if a in "0123456789" and b in "0123456789":
        print(int(a)-int(b))
sub("8","6")
Q81. Write a code for Deleting the active items from the list
from tkinter import *

root = Tk()
root.title("Delete Active Item")
root.geometry("300x300")

listbox = Listbox(root, width=30, height=10)
listbox.pack(pady=10)

items = ["Apple", "Banana", "Mango", "Orange", "Grapes"]
for item in items:
    listbox.insert(END, item)
def delete_item():
    listbox.delete(ACTIVE)

btn = Button(root, text="Delete", command=delete_item)
btn.pack()

root.mainloop()'''

































