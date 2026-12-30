import math

def readians_to_degrees(radians):
    degrees = radians * (180/math.pi)
    return round(degrees,1)

print(readians_to_degrees(1))
print(readians_to_degrees(20))
print(readians_to_degrees(50))
