Write a function calculate_bmi(weight_kg, height_m) that returns the Body Mass
Index (BMI), rounded to two decimal places.
Formula: BMI = weight / (height * height)
Test Cases:

calculate_bmi(70, 1.75) → 22.86
calculate_bmi(90, 1.8) → 27.78
def calculate_bmi(weight,height):
    bmi = round(weight/(height*height),2)
    print(bmi)
calculate_bmi(70, 1.75)
calculate_bmi(90, 1.8)
Q2. Filter Even Numbers
Write a function filter_even(numbers) that takes a list of integers and returns a new list
containing only the even numbers.
Test Cases:

filter_even([1, 2, 3, 4, 5, 6]) → [2, 4, 6]
filter_even([11, 15, 21]) → []
def filter_even(numbers):
    a = []
    for i in numbers:
       if i%2==0:
        a.append(i)
    print(a)
filter_even([1,2,3,4,5,6])
filter_even([11,15,21])


Q3. Generate Multiplication Table
Create a function generate_table(n) that returns the multiplication table of a number n
from 1 to 10 in a list format.
Test Cases:

generate_table(2) → [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
generate_table(5) → [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]

def generate_table(n):
    a = []
    for i in range(1,11):
        i = i*n
        a.append(i)
    print(a)
generate_table(2)
generate_table(5)


Q4. Check Anagram
Write a function is_anagram(str1, str2) that returns True if both strings are
anagrams of each other, ignoring case and spaces.
Test Cases:

is_anagram("listen", "silent") → True
is_anagram("Hello", "Olelh") → True
is_anagram("apple", "pale") → False



def is_anagram(str1, str2):
    if len(str1) != len(str2):
        return False
    return sorted(str1) == sorted(str2)
print(is_anagram("listen", "silent")) 
print(is_anagram("Hello", "olelH"))
print(is_anagram("apple", "pale"))   


Q5. Count Word Occurrences
Write a function count_words(text) that takes a sentence and returns a dictionary
mapping each word to its frequency.
Test Cases:

count_words("this is a test this is") → {'this': 2, 'is': 2,
'a': 1, 'test': 1}
count_words("hello hello world") → {'hello': 2, 'world': 1}
def count_words(text):
    counts = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return counts

print(count_words("this is a test this is"))
print(count_words("hello hello world"))

Write a function format_invoice(item, quantity, price) that returns a string in the
format:
"{item} x{quantity} @ ₹{price} = ₹{total}"
Where total = quantity × price
Test Cases:

format_invoice("Pen", 3, 10) → "Pen x3 @ ₹10 = ₹30"
format_invoice("Notebook", 2, 45) → "Notebook x2 @ ₹45 = ₹90"

def format_invoice(item,quantity,price):
    total = quantity * price
    print(f'{item} x{quantity} @ ₹{price} = ₹{total}')
format_invoice("Pen", 3, 10)
format_invoice("Notebook", 2, 45)



Q9. Find All Factors of a Number
Write a function get_factors(n) that returns a list of all positive factors of n in
ascending order.

Python

Python
Test Cases:

get_factors(12) → [1, 2, 3, 4, 6, 12]
get_factors(17) → [1, 17]
get_factors(28) → [1, 2, 4, 7, 14, 28]
a = []

def get_factors(n):
    if n > 12:
        print(a)
        return
    if 12 % n == 0:
        a.append(n)
    get_factors(n + 1)

get_factors(1)

Q8. Create Email Address
Write a function create_email(first_name, last_name, domain) that returns an
email in the format:
firstname.lastname@domain.com
All values should be converted to lowercase.
Test Cases:

create_email("John", "Doe", "gmail") → "john.doe@gmail.com"
create_email("ALICE", "Smith", "yahoo") →
"alice.smith@yahoo.com"


def create_email(first_name, last_name, domain):
    return f"{first_name}.{last_name}@{domain}.com".lower()
print(create_email("John", "Doe","gmail"))
          
1. Add Two Numbers
Input Prompt:

Enter two numbers: 5 10

Output:

The sum is: 15


def sum(n1,n2):
    print("the sum is:",n1+n2)
sum(5,10)

2. Square a Number
Input Prompt:

Enter a number: 4

Output:

The square is: 16

def square(n):
    print("the square is:",n*n)
square(4)


3. Area of a Circle
Input Prompt:

Enter radius: 3

Output:

Area of circle is: 28.26


def area(radius):
    pi = 3.14
    print("area of circle is :",round(pi*radius*radius,2))
area(3)

4. Greet the User
Input Prompt:

Enter your name: Alice

Output:

Hello, Alice


def greet():
    name = input("enter your name:")
    print("hello,",name)
greet()



5. Convert Celsius to Fahrenheit
Input Prompt:

Enter temperature in Celsius: 37

Output:

Temperature in Fahrenheit: 98.6


def temp():
    cel = float(input("enter temperature in celsius:"))
    far = (cel*1.8) + 32
    print("temperature in fahrenheit:",round(far,2))
temp()

6. Multiply Three Numbers
Input Prompt:

Enter three numbers: 2 3 4

Output:

Product is: 24


def multiply():
    a,b,c = map(int,input("enter three numbers:").split())
    print("product is :",a*b*c)
multiply()



7. Calculate Simple Interest
Input Prompt:

Enter Principal, Rate, and Time: 1000 5 2

Output:

Simple Interest is: 100.0


def si(p,r,t):
    return (p*t*r)/100
p,r,t = map(float,input("enter principal,rate,time:").split())
print("simple interest:",si(p,r,t))


8. Find Length of a String
Input Prompt:

Enter a string: hello

Output:

Length of string is: 5

def length():
    c = 0
    s = input("enter a string:")
    for i in s:
        c += 1
    print(c)
length()

def length():
    s = input("enter a string:")
    print(len(s))
length()

9. Append to a List
Input Prompt:

Enter list elements separated by space: 1 2 3
Enter element to append: 4

Output:

Updated list: [1, 2, 3, 4]      

def elements():
    s = list(map(int, input("Enter list elements separated by space: ").split()))
    t = int(input("Enter element to append: "))
    s.append(t)
    print(s)

elements()


10. Double Each Element in a List
Input Prompt:

Enter list elements: 1 2 3

Output:

Doubled list: [2, 4, 6]


def double():
    a = list(map(int,input("enter list elements:").split()))
    b = []
    for i in a:
        i*=2
        b.append(i)
    print("doubled list:",b)
double()


















