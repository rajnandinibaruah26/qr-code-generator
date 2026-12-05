# Python QR Code Generator

Python command line utility for generating QR codes with customizable features like smart presets for URLs, Wi-Fi, vCards and pre-filled emails.

## Features

- **4 Smart Presets:**
  - **URL / Text:** Share your GitHub, LinkedIn and other social media or portfolio links
  - **Wi-Fi Network:** Instant-connecting Wi-Fi QR (`WPA`, `WEP`, or unprotected connections)
  - **vCard Contact:** Store name, telephone number, email and website address with one QR scan
  - **Email (`mailto:`):** Pre-filled recipient, subject and message text
- Customize QR code's foreground and background colors using color names or hexadecimal codes (`#1a1b27`)
- Saves PNG files automatically in `output/` directory

## Installation

```bash
pip install -r requirements.txt
```

## Running

```bash
python qr_generator.py
```

### Example (Wi-Fi Preset)

```text
=== Python QR Code Generator ===
1. URL / Plain Text
2. Wi-Fi Network
3. vCard Contact
4. Email (mailto)

Choose a preset (1-4): 2
Wi-Fi Network Name (SSID): CampusWiFi
Security (WPA / WEP / nopass) [WPA]: WPA
Wi-Fi Password: ********
Output filename [wifi_qr.png]: campus_wifi.png
QR color [black]: #1a1b27
Background color [white]: white
QR code saved to: output/campus_wifi.png
```

## File Structure

```text
qr-code-generator/
  qr_generator.py
  requirements.txt
  output/            # Automatically generated on QR generation
  README.md
```
