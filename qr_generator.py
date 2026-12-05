from pathlib import Path
from urllib.parse import quote
import qrcode


OUTPUT_DIR = Path("output")


def generate_qr(
    data: str,
    filename: str = "qrcode.png",
    fill_color: str = "black",
    back_color: str = "white",
) -> Path:
    OUTPUT_DIR.mkdir(exist_ok=True)
    if not filename.lower().endswith(".png"):
        filename += ".png"

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    output_path = OUTPUT_DIR / filename
    img.save(output_path)
    return output_path


def escape_wifi(value: str) -> str:
    for ch in ("\\", ";", ",", ":"):
        value = value.replace(ch, f"\\{ch}")
    return value


def build_url_payload() -> tuple[str, str]:
    data = input("Enter URL or text: ").strip()
    return data, "url_qr.png"


def build_wifi_payload() -> tuple[str, str]:
    ssid = input("Wi-Fi Network Name (SSID): ").strip()
    if not ssid:
        return "", "wifi_qr.png"
    security = input("Security (WPA / WEP / nopass) [WPA]: ").strip().upper() or "WPA"
    if security not in {"WPA", "WEP", "NOPASS"}:
        security = "WPA"
    password = "" if security == "NOPASS" else input("Wi-Fi Password: ").strip()
    sec_value = "nopass" if security == "NOPASS" else security
    payload = f"WIFI:T:{sec_value};S:{escape_wifi(ssid)};P:{escape_wifi(password)};;"
    return payload, "wifi_qr.png"


def build_vcard_payload() -> tuple[str, str]:
    name = input("Full Name: ").strip()
    if not name:
        return "", "contact_qr.png"
    phone = input("Phone Number (optional): ").strip()
    email = input("Email (optional): ").strip()
    website = input("Website / GitHub URL (optional): ").strip()

    lines = ["BEGIN:VCARD", "VERSION:3.0", f"FN:{name}"]
    if phone:
        lines.append(f"TEL:{phone}")
    if email:
        lines.append(f"EMAIL:{email}")
    if website:
        lines.append(f"URL:{website}")
    lines.append("END:VCARD")
    return "\n".join(lines), "contact_qr.png"


def build_email_payload() -> tuple[str, str]:
    recipient = input("Recipient Email: ").strip()
    if not recipient:
        return "", "email_qr.png"
    subject = input("Subject (optional): ").strip()
    body = input("Message (optional): ").strip()

    params = []
    if subject:
        params.append(f"subject={quote(subject)}")
    if body:
        params.append(f"body={quote(body)}")
    query = f"?{'&'.join(params)}" if params else ""
    return f"mailto:{recipient}{query}", "email_qr.png"


def main() -> None:
    print(
        "\n=== Python QR Code Generator ===\n"
        "1. URL / Plain Text\n"
        "2. Wi-Fi Network\n"
        "3. vCard Contact\n"
        "4. Email (mailto)\n"
    )
    choice = input("Choose a preset (1-4): ").strip()

    builders = {
        "1": build_url_payload,
        "2": build_wifi_payload,
        "3": build_vcard_payload,
        "4": build_email_payload,
    }

    if choice not in builders:
        print("Invalid choice. Please enter a number from 1 to 4.")
        return

    payload, default_name = builders[choice]()
    if not payload:
        print("Error: Required field cannot be empty.")
        return

    filename = input(f"Output filename [{default_name}]: ").strip() or default_name
    fill_color = input("QR color [black]: ").strip() or "black"
    back_color = input("Background color [white]: ").strip() or "white"

    try:
        saved_path = generate_qr(payload, filename, fill_color, back_color)
        print(f"QR code saved to: {saved_path}")
    except ValueError as err:
        print(f"Could not generate QR code (check color names): {err}")


if __name__ == "__main__":
    main()
