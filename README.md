# LSB Steganography Tool

A Python-based command-line tool for hiding and revealing text messages within image files using Least Significant Bit (LSB) steganography.

## Overview

This tool allows you to encode secret text messages into image files by modifying the least significant bits of each pixel's RGB values. The changes are imperceptible to the human eye, making it an effective way to hide information in plain sight.

## Features

- Encode text messages into PNG images
- Decode hidden messages from images
- Automatic message delimiter for reliable extraction
- Capacity checking to ensure messages fit within images
- Error handling for common issues

## Requirements

- Python 3.x
- Pillow (PIL)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/AhmetGultekin0/lsb-steganography-tool.git
cd lsb-steganography-tool
```

2. Install dependencies:
```bash
pip install Pillow
```

## Usage

### Encoding a Message

To hide a text message in an image:

```bash
python steganography.py encode -i input_image.png -m "Your secret message" -o output_image.png
```

Arguments:
- `-i, --image`: Path to the original input image
- `-m, --message`: The text message you want to hide
- `-o, --output`: Path for the output image (PNG format recommended)

### Decoding a Message

To extract a hidden message from an image:

```bash
python steganography.py decode -i encoded_image.png
```

Arguments:
- `-i, --image`: Path to the image containing the hidden message

### Examples

Encode example:
```bash
python steganography.py encode -i photo.png -m "This is a secret message" -o secret_photo.png
```

Decode example:
```bash
python steganography.py decode -i secret_photo.png
```

## How It Works

The tool uses LSB (Least Significant Bit) steganography:

1. **Encoding**: The text message is converted to binary and embedded into the least significant bits of the RGB values of each pixel. A delimiter (binary `11111111`) is appended to mark the end of the message.

2. **Decoding**: The tool reads the least significant bit of each RGB value sequentially until it encounters the delimiter, then reconstructs the original message.

## Important Notes

- Always use PNG format for output images. Other formats (like JPEG) use lossy compression that will corrupt the hidden data.
- The maximum message capacity depends on the image size: `width × height × 3` bits.
- The tool automatically checks if your message fits within the image capacity.
- The encoded image will be visually identical to the original.

## Limitations

- Only supports text messages (no binary files)
- Requires lossless image formats (PNG recommended)
- Message size is limited by image dimensions
- No encryption is applied (messages are only hidden, not encrypted)

## Version

Current version: 1.0

## Command-Line Options

```bash
python steganography.py -h          # Display help
python steganography.py -v          # Display version
python steganography.py encode -h   # Display encoding help
python steganography.py decode -h   # Display decoding help
```

## Error Handling

The tool provides clear error messages for common issues:
- File not found
- Message too large for image capacity
- Incorrect output format
- Corrupted or invalid encoded data
