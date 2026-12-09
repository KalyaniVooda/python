#
x = []
for i in range(1,11):
    x.append(i)
print(x)

#
a = [56,77,99,100,64,32,25,83,11,5,44]
b = []
c = []
for i in range(len(a)):
    if a[i]%2==0:
        b.append(a[i])
    else:
        c.append(a[i])
print(sorted(b),"even numbers")
print(sorted(c),"odd numbers")

#
a = [5,7,9,10,6,2,8,3,1,5,4]
square = []
cube = []
for i in range(len(a)):
    square.append(a[i]**2)
    cube.append(a[i]**3)
print(square)
print(cube)


#
a = [56,77,99,100,64,32,25,83,11,5,44]
for i in a[:]:
    if i % 2 != 0:
        a.remove(i)
print(a)
    
#
a = [10,20,30,40,50]  
b = []                  
total = 0
for i in a:
    b.append(i)            
    total += i      
print(a)
print(b)
print(total)      

#
a = [5,7,9,10,6,2,8,3,1,5,4]
square = []
cube = []
for i in a:
    square.append(i**2)
    cube.append(i**3)
print(square)
print(cube)









