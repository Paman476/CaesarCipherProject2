import os
from PIL import Image
import numpy as np

# Folder jisme image hai
folder_path = "C:\\Users\\ashok\\Desktop\\CaesarCipherProject2"

# Automatically pick first image (.jpg or .png)
image_name = None
for file in os.listdir(folder_path):
    if file.endswith(".jpg") or file.endswith(".png"):
        image_name = file
        break

if image_name is None:
    print("Folder me koi image nahi hai! Please folder me image add karo.")
    exit()

image_path = os.path.join(folder_path, image_name)
image = Image.open(image_path)
image_array = np.array(image)
print("Image loaded:", image_name)

# Functions
def encrypt_image(img_array, key):
    # Cast to int16 to avoid uint8 overflow
    return ((img_array.astype(np.int16) + key) % 256).astype(np.uint8)

def decrypt_image(img_array, key):
    # Cast to int16 to avoid uint8 overflow
    return ((img_array.astype(np.int16) - key) % 256).astype(np.uint8)

# Menu
print("\nSelect an option:")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter 1 or 2: ")

# Key input
key = int(input("Enter a number key (e.g., 50): "))

if choice == "1":
    # Encrypt
    encrypted_array = encrypt_image(image_array, key)
    encrypted_image_path = os.path.join(folder_path, "encrypted_" + image_name)
    Image.fromarray(encrypted_array).save(encrypted_image_path)
    print("Encrypted image saved as:", encrypted_image_path)

elif choice == "2":
    # Decrypt
    encrypted_image_path = os.path.join(folder_path, "encrypted_" + image_name)
    if not os.path.exists(encrypted_image_path):
        print("Encrypted image not found! Pehle encrypt karo.")
        exit()
    encrypted_image = Image.open(encrypted_image_path)
    encrypted_array = np.array(encrypted_image)
    decrypted_array = decrypt_image(encrypted_array, key)
    decrypted_image_path = os.path.join(folder_path, "decrypted_" + image_name)
    Image.fromarray(decrypted_array).save(decrypted_image_path)
    print("Decrypted image saved as:", decrypted_image_path)

else:
    print("Invalid choice! Please run again and select 1 or 2.")
