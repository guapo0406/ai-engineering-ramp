import os
import sys

from PIL import Image, ImageOps


def main():
    if len(sys.argv) != 3:
        sys.exit("Expected two command-line arguments")

    input_path = sys.argv[1]
    output_path = sys.argv[2]
    input_extension = os.path.splitext(input_path)[1].lower()
    output_extension = os.path.splitext(output_path)[1].lower()

    valid_extensions = {".jpg", ".jpeg", ".png"}
    if input_extension not in valid_extensions or output_extension not in valid_extensions:
        sys.exit("Invalid input or output")
    if input_extension != output_extension:
        sys.exit("Input and output extensions must match")

    try:
        with Image.open(input_path) as photo, Image.open("shirt.png") as shirt:
            photo = ImageOps.fit(photo, shirt.size)
            photo.paste(shirt, shirt)
            photo.save(output_path)
    except FileNotFoundError:
        sys.exit("Input file does not exist")


if __name__ == "__main__":
    main()
