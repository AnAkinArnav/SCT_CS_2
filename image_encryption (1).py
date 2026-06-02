from PIL import Image
import os


def xor_pixels(img, key=42):
    pixels = []

    for pixel in img.getdata():
        pixels.append(tuple(value ^ key for value in pixel))

    output = Image.new(img.mode, img.size)
    output.putdata(pixels)
    return output


def invert_pixels(img):
    pixels = [
        tuple(255 - value for value in pixel)
        for pixel in img.getdata()
    ]

    output = Image.new(img.mode, img.size)
    output.putdata(pixels)
    return output


def shift_pixels(img, shift):
    pixels = [
        tuple((value + shift) % 256 for value in pixel)
        for pixel in img.getdata()
    ]

    output = Image.new(img.mode, img.size)
    output.putdata(pixels)
    return output


def swap_pixels(img):
    pixels = []

    for pixel in img.getdata():

        if len(pixel) == 4:
            r, g, b, a = pixel
            pixels.append((b, g, r, a))
        else:
            r, g, b = pixel
            pixels.append((b, g, r))

    output = Image.new(img.mode, img.size)
    output.putdata(pixels)
    return output


def load_image(path):
    img = Image.open(path)

    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGB")

    return img


def save_image(img, original_path, suffix):
    name, _ = os.path.splitext(original_path)

    output_file = f"{name}{suffix}.png"
    img.save(output_file)

    return output_file


def get_number(msg, low=0, high=255):
    while True:
        try:
            value = int(input(msg))

            if low <= value <= high:
                return value

            print(f"Enter a value between {low} and {high}")

        except ValueError:
            print("Invalid input")


def main():

    print("Image Encryption Tool")

    while True:

        path = input("\nImage path: ").strip().strip('"')

        if not os.path.exists(path):
            print("File not found")
            continue

        try:
            img = load_image(path)
        except Exception as e:
            print("Error:", e)
            continue

        print("\n1. XOR")
        print("2. Invert")
        print("3. Shift")
        print("4. Swap RGB")

        choice = input("Choice: ")

        if choice == "1":

            key = 42

            if input("Custom key? (y/n): ").lower() == "y":
                key = get_number("Key: ")

            result = xor_pixels(img, key)
            suffix = f"_xor{key}"

        elif choice == "2":
            result = invert_pixels(img)
            suffix = "_invert"

        elif choice == "3":
            shift = get_number("Shift value: ")
            result = shift_pixels(img, shift)
            suffix = f"_shift{shift}"

        elif choice == "4":
            result = swap_pixels(img)
            suffix = "_swap"

        else:
            print("Invalid option")
            continue

        output = save_image(result, path, suffix)

        print(f"\nSaved: {output}")

        if input("\nRun again? (y/n): ").lower() != "y":
            break


if __name__ == "__main__":
    main()