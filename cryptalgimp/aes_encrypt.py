from cryptography.fernet import Fernet

print("=== AES Encryption and Decryption Tool ===")

# Generate key
key = Fernet.generate_key()
cipher = Fernet(key)

message = input("Enter Message: ")

encrypted = cipher.encrypt(message.encode())

print("\nGenerated Key:")
print(key.decode())

print("\nEncrypted Message:")
print(encrypted.decode())

decrypted = cipher.decrypt(encrypted)

print("\nDecrypted Message:")
print(decrypted.decode())

print("\nOperation Successful!")