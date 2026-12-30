import zlib
string = "hello world!hello world!hello world!hello world!"

compressed_string = zlib.compress(string.encode())

decompressed_string = zlib.decompress(compressed_string).decode()

print("Original string: ",string)
print("Compressed string: ", compressed_string)
print("Decompressed string: ",decompressed_string)
