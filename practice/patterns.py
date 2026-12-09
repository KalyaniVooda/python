'''n = int(input())
for i in range(5):
    for j in range(n-i):
        print(j,end = ' ')
    print()'''

'''n = int(input())
for row in range(n):
    for col in range(n):
        if row == 0 or row == n-1 or row + col == n-1:
            print('*',end = ' ')
        else:
            print(' ',end=' ')
    print()'''

'''n = int(input())
for row in range(n):
    for col in range(n):
        if row+col == n-1 or row == col:
            print('*',end = ' ')
        else:
            print(' ',end=' ')
    print()'''

'''n = int(input())
for row in range(n):
    for col in range(row):
        print('*',end = ' ')      
    print()

n = int(input())
for row in range(1,n+1):
    for col in range(row):
        print(row,end = ' ')      
    print()

n = int(input())
for row in range(n):
    for col in range(n-row):
        print(col,end = ' ')      
    print()'

n = int(input())
for i in range(n):
    for j in range(n):
        print(int(~(j%2)),end = ' ')
    print()


n = int(input())
for i in range(n):
    for j in range(n):
        if i == n//2 or (j==0 and i > n//2) or (j==n-1 and i>n//2)or (i+j == n//2 and i < n//2) or (j-i == n//2 and i <n//2):
            print('*',end =' ')
        else:
            print(' ',end = ' ')
    print()'''


'''n = int(input())
for i in range(n):
    for j in range(n):
        if (i == n//2 and j != n-1) or i == 0 or i == n-1 or j == 0 or (j == n-1 and i != n//2):
            print('*',end = ' ')
        else:
            print(' ',end = ' ')
    print()


n = int(input())
for i in range(n):
    for j in range(n):
        if i == 0 or j == 0 or i == n-1:
            print('*',end = ' ')
        else:
            print(' ',end = ' ')
    print()


n = int(input())
for i in range(n):
    for j in range(n):
        if (i == 0 and j != n-1) or j == 0 or (i == n-1 and j != n-1) or (i != 0 and i != n-1 and j== n-1):
                print('*',end = ' ')
        else:
            print(' ',end = ' ')
    print()


n = int(input())
for i in range(n):
    for j in range(i):
        print('*',end=' ')
    print()

n = int(input())
for i in range(n+1):
    for j in range(1,i+1):
        print(j,end= ' ')
    print()

        
n = int(input())
for i in range(n):
    for j in range(n-i):
        print('*',end= ' ')
    print()
    
n = int(input())
for i in range(n):
    for j in range(n):
        if i == j or i + j == n-1:
            print('*',end= ' ')
        else:
            print(' ',end = ' ')
    print()'''


'''n = int(input())

for i in range(n):
    for j in range(n - i - 1):
        print(" ", end=" ")
    for k in range(2 * i + 1):
        print("*", end=" ")
    print()

n = int(input())

# Loop goes backward: from n-1 down to 0
for i in range(n - 1, -1, -1):
    # 1. Print the leading spaces
    for j in range(n - i - 1):
        print(" ", end=" ")
        
    # 2. Print the numbers (starting from 1 up to 2*i + 1)
    for k in range(1, (2 * i + 1) + 1):
        print(k, end=" ")
        
    print()'''
























            
            
