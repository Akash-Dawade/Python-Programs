def is_curzon(num):
    numertaor = 2 ** num + 1
    denominator = 2 * num + 1
    return numertaor % denominator == 0

print(is_curzon(5))
print(is_curzon(10))
print(is_curzon(5252))
print(is_curzon(5145))
