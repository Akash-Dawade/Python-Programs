def fibonacci(n):
    sequence = [0,1]
    [sequence.append(sequence[-1]+sequence[-2]) for _ in range(2,n)]
    return sequence
try:
    n = int(input("Enter the value for n: "))
    result = fibonacci(n)
    print(','.join(map(str,result)))
except ValueError:
    print("invalid input. Please enter a valid integer for n.")
