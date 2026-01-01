from PIL import Image
import os

def encrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()
    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            pixels[x, y] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256
            )

    img.save(output_image)
    print("✅ Image encrypted successfully!")


def decrypt_image(input_image, output_image, key):
    img = Image.open(input_image)
    pixels = img.load()
    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            pixels[x, y] = (
                (r - key) % 256,
                (g - key) % 256,
                (b - key) % 256
            )

    img.save(output_image)
    print("✅ Image decrypted successfully!")


# ------------ MAIN PROGRAM ------------

print("🔐 IMAGE ENCRYPTION TOOL")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter choice (1 or 2): ")

try:
    key = int(input("Enter secret key (0–255): "))
    if key < 0 or key > 255:
        raise ValueError
except ValueError:
    print("❌ Invalid key! Enter a number between 0 and 255.")
    exit()

image_name = input("Enter image filename (example: test.png): ")

if not os.path.exists(image_name):
    print("❌ Image file not found!")
    exit()

if choice == "1":
    encrypt_image(image_name, "encrypted.png", key)

elif choice == "2":
    decrypt_image(image_name, "decrypted.png", key)

else:
    print("❌ Invalid choice!")
