input_sequence = input("Enter the sequence of whitespace words: ")

words = set(input_sequence.split())
sorted_words = sorted(words)

result = ' '.join(sorted_words)
print("Result:", result)