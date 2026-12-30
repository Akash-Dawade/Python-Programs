def evenly_divisible(a,b,c):
    total = 0
    for num in range(a,b + 1):
        if num % c == 0:
            total += num
    return total

print(evenly_divisible(12,20,2))
print(evenly_divisible(122,200,2))
print(evenly_divisible(12,2120,2))
