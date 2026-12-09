#1. Positive or Negative
number = int(input('Enter Number:'))
if number >= 0:
    print('positive number')
else:
    print('Negative number')

#2.Even or Odd
num = int(input('enter number:'))
if num % 2 == 0:
    print('Even Number')
else:
    print('Odd Number')

    
#3.Divisible by 5
a = int(input('enter the number:'))
if a%5 == 0:
    print('Divisible by 5')
else:
    print('Not divisible by 5')

#4. Divisible by 3 and 7
b = int(input('enter the number:'))
if b % 3 == 0 and b % 7 == 0:
        print('Divisible by both 3 and 7')
else:
    print('Not Divisible by both 3 and 7')

#5. Check if number is square of another

a,b = list(map(int,input().split()))
if a == b**2:
    print(f'{a} is square of {b}')
elif b == a**2:
    print(f'{b} is square of {a}')
else:
    print('none')
#6. Check if character is vowel
s = input('enter value:')
if s.lower() in 'aeiou':
    print('vowel')
else:
    print('not a vowel')
