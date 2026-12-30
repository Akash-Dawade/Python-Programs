input_sequence = input("Enter the comma-serated sequence of words: ")

words = input_sequence.split(',')
sorted_words = sorted(words)

sorted_sequence = ','.join(sorted_words)

print("sorted words:",sorted_sequence)