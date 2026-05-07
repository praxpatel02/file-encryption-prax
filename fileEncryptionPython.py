def encrypt_file(input_file, output_file, key):
    with open(input_file, 'rb') as f:
        data = f.read()

    encrypted_list = []

    for byte in data:
        new_byte = (byte + key) % 256
        encrypted_list.append(new_byte)

    encrypted_data = bytes(encrypted_list)

    with open(output_file, 'wb') as f:
        f.write(encrypted_data)

    print("File encrypted successfully!")


def decrypt_file(input_file, output_file, key):
    with open(input_file, 'rb') as f:
        data = f.read()

    decrypted_list = []

    for byte in data:
        new_byte = (byte - key) % 256
        decrypted_list.append(new_byte)

    decrypted_data = bytes(decrypted_list)

    with open(output_file, 'wb') as f:
        f.write(decrypted_data)

    print("File decrypted successfully!")


print("1. Encrypt File")
print("2. Decrypt File")

choice = input("Enter choice (1/2): ")
input_file = input("Enter input file name: ")
output_file = input("Enter output file name: ")
key = int(input("Enter key: "))

if choice == '1':
    encrypt_file(input_file, output_file, key)
elif choice == '2':
    decrypt_file(input_file, output_file, key)
else:
    print("Invalid choice")