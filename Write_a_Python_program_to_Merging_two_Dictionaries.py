# Using the update method
dict1 = {'a':1,'b':2}
dict2 = {'c':3,'d':4}
dict1.update(dict2)

print("Merged dictionary (using update()):",dict1)

# Using the unpacking method
dict3 = {'a':1,'b':2}
dict4 = {'c':3,'d':4}
merged_dict = {**dict3,**dict4}

print("Merged dictionary(using dictionary unpacking):", merged_dict)
