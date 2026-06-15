from modules.hashing import calculate_hash

file_path = "test_folder/sample.txt"

hash_value = calculate_hash(file_path)

print("SHA-256 Hash:")
print(hash_value)
