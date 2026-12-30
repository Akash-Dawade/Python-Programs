x,y = map(int, input("Enter two digits (X,Y):").split(','))

array = [[0 for j in range(y)] for i in range(x)]

for i in range(x):
    for j in range(y):
        array[i][j] = i * j

for row in array:
    print(row)