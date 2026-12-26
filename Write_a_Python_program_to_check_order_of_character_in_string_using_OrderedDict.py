from collections import OrderedDict

def check_order(string,reference):
    string_dict = OrderedDict.fromkeys(string)
    reference_dict = OrderedDict.fromkeys(reference)
    return string_dict == reference_dict

input_string = "Hello world"
reference_string = "Helo wold"

if check_order(input_string,reference_string):
    print("The order of collection in the input string matches the reference string.")
else:
    print("The order of collection in the input string does not  matches the reference string.")
