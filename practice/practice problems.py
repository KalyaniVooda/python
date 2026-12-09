'''n = int(input())
if n <= 250000:
    print(n)
elif 250001<=n<=500000:
    n = n*0.05
    print(n)
elif 500001<=n<=100000:
    n = n*0.20
    print(n)
else:
    n = n*0.30
    print(n)

n=int(input("No of persons: "))
cost=0
for i in range(n):
    age=int(input("Enter the age: "))
    if age<5:
        continue
    elif 5<=age<=18:
        cost+=100
    elif 19<=age<=60:
        cost+=150
    elif age>60:
        cost+=120

print(cost)


units = int(input())
bill = 0
if units <= 100:
    bill+=units*1.5
elif 101<=units<=200:
    bill+=150+(units-100)*2.5
elif 201<=units<=500:
    bill+=400+(units-100)*4
else:
    bill+=1600+(units-100)*6
print(bill)



hour = int(input())
amount = 0
if hour<=2:
    amount += 30
elif 2<hour<24:
    amount+=30+(hour-2)*10
elif hour == 24:
    amount = 200
print(amount)

product = input()
quantity = int(input())
if quantity == 0:
    print(f'{product}:{'Out of stock'}')
    if 1<=quantity<=10:
        print(f'{product}:{'Low stock'}')
        if 11<=quantity<=50:
            print(f'{product}:{'In stock'}')
            if quantity>50:
                print(f'{product}:{'overstocked'}')

n = int(input())
for i in range(n):
    for j in range(n):
        if i == j or ((i+j)%2 ==0) :
            print(0,end=' ')
        else:
            print(1,end=' ')
    print()


ch = int(input())
pe = int(input())
if ch == 1:
    print(pe*500)
elif ch == 2:
    print(pe*1300)
elif ch == 3:
    print(pe*5000)



amount=float(input("Enter the amount: "))
discount=0
if 0<=amount<1000:
    discount=0
elif 1000<=amount<5000:
    discount=amount*0.05
elif 5000<=amount<10000:
    discount=amount*0.1
elif amount>10000:
    discount=amount*0.15

print(amount-discount)'''




pas = int(input())
for i in range(3):
    pin = int(input())
    if pin == pas:
        print('access granted')
        break
else:
    print('atm blocked.try again later')
































        
