from pathlib import Path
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


def main() -> None:
    print("=== Python QR Code Generator ===")
    data = input("Enter URL or text: ").strip()
    if not data:
        print("Error: URL or text cannot be empty.")
        return

    filename = input("Output filename [qrcode.png]: ").strip() or "qrcode.png"
    fill_color = input("QR color [black]: ").strip() or "black"
    back_color = input("Background color [white]: ").strip() or "white"

    try:
        saved_path = generate_qr(data, filename, fill_color, back_color)
        print(f"QR code saved to: {saved_path}")
    except ValueError as err:
        print(f"Could not generate QR code (check color names): {err}")


if __name__ == "__main__":
    main()
