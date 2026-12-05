# Python QR Code Generator

A lightweight Python CLI tool that turns any URL or text (such as your GitHub, LinkedIn, or portfolio link) into a clean PNG QR code with customizable colors.

## Features

- Generates high-resolution PNG QR codes from any URL or text
- Supports custom foreground and background colors (color names or hex codes like `#1a1b27`)
- Automatically saves generated images into an `output/` folder
- Auto-sizes QR version based on input length

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python qr_generator.py
```

### Example

```text
=== Python QR Code Generator ===
Enter URL or text: [https://github.com/rajnandinibaruah26](https://github.com/rajnandinibaruah26)
Output filename [qrcode.png]: github_qr.png
QR color [black]: #1a1b27
Background color [white]: white
QR code saved to: output/github_qr.png
```

## Project Structure

```text
qr-code-generator/
  qr_generator.py
  requirements.txt
  output/            # Created automatically when you generate a QR code
  README.md
```
