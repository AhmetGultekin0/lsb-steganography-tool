from PIL import Image
import argparse


def text_to_binary(text: str) -> str:
    return ''.join(format(ord(char), '08b') for char in text)


def encode(image_path: str, secret_message: str, output_path: str) -> None:
    try:
        image = Image.open(image_path, 'r')
    except FileNotFoundError:
        print(f"Error: The file '{image_path}' was not found.")
        return

    if not output_path.lower().endswith(".png"):
        print("Warning: Output file should have a .png extension. Other formats might corrupt the hidden data.")
        print("Operation cancelled.")
        return

    width, height = image.size
    max_capacity = width * height * 3

    secret_message_binary = text_to_binary(secret_message) + '11111111'
    required_capacity = len(secret_message_binary)

    if required_capacity > max_capacity:
        print(
            f"Error: The message is too long for this image. Maximum capacity is {max_capacity} bits, but your message requires {required_capacity} bits.")
        print("Please choose a larger image or shorten your message.")
        return

    pixels = image.load()
    data_index = 0

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y][:3]

            if data_index < required_capacity:
                r_binary = format(r, '08b')[:-1] + secret_message_binary[data_index]
                r = int(r_binary, 2)
                data_index += 1

            if data_index < required_capacity:
                g_binary = format(g, '08b')[:-1] + secret_message_binary[data_index]
                g = int(g_binary, 2)
                data_index += 1

            if data_index < required_capacity:
                b_binary = format(b, '08b')[:-1] + secret_message_binary[data_index]
                b = int(b_binary, 2)
                data_index += 1

            pixels[x, y] = (r, g, b)

            if data_index >= required_capacity:
                break
        if data_index >= required_capacity:
            break

    image.save(output_path)
    print(f"Message successfully hidden in '{output_path}'.")


def decode(image_path: str) -> str | None:
    try:
        image = Image.open(image_path, 'r')
    except FileNotFoundError:
        print(f"Error: The file '{image_path}' was not found.")
        return None

    binary_data = ""
    stop_delimiter = "11111111"
    pixels = image.load()
    width, height = image.size

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y][:3]
            binary_data += format(r, '08b')[-1]
            binary_data += format(g, '08b')[-1]
            binary_data += format(b, '08b')[-1]

            if binary_data.endswith(stop_delimiter):
                message_bits = binary_data[:-len(stop_delimiter)]
                message = ""
                try:
                    for i in range(0, len(message_bits), 8):
                        byte = message_bits[i:i + 8]
                        if len(byte) < 8: continue
                        message += chr(int(byte, 2))
                except ValueError:
                    print("Error: Could not decode the data in the image. The file might be corrupted.")
                    return None
                return message

    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Python LSB Steganography Tool",
                                     epilog="Example: python %(prog)s encode -i in.png -m 'message' -o out.png")
    parser.add_argument("-v", "--version", action="version", version="%(prog)s 1.0")

    subparsers = parser.add_subparsers(dest="command", required=True, help="Action to perform: encode or decode")

    encode_parser = subparsers.add_parser("encode", help="Hides a text message in an image file.")
    encode_parser.add_argument("-i", "--image", required=True, help="The original input image file.")
    encode_parser.add_argument("-m", "--message", required=True, help="The text message to hide.")
    encode_parser.add_argument("-o", "--output", required=True,
                               help="The path for the output image with the hidden message (.png recommended).")

    decode_parser = subparsers.add_parser("decode", help="Reveals a hidden message from an image file.")
    decode_parser.add_argument("-i", "--image", required=True, help="The image file containing a hidden message.")

    args = parser.parse_args()

    if args.command == "encode":
        if not args.message:
            print("Error: The message to hide cannot be empty.")
        else:
            encode(image_path=args.image, secret_message=args.message, output_path=args.output)
    elif args.command == "decode":
        decoded_message = decode(image_path=args.image)
        if decoded_message:
            print("\n--- MESSAGE FOUND ---")
            print(decoded_message)
            print("---------------------")
        else:
            print("No decipherable message was found in the image.")
