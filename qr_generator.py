import qrcode
import os

def generate_qr_code(data, filename="my_qr_code.png"):
    """Generates a QR code from the provided data and saves it as an image."""
    
    print(f"\nGenerating QR Code for: '{data}'...")
    
    # Configure the QR code instance
    qr = qrcode.QRCode(
        version=1,  # Controls the size of the QR Code (1 to 40)
        error_correction=qrcode.constants.ERROR_CORRECT_H, # High error correction (up to 30%)
        box_size=10, # Size of each 'box' in pixels
        border=4,    # Thickness of the border
    )
    
    # Add data and compile
    qr.add_data(data)
    qr.make(fit=True)
    
    # Create an image from the QR Code instance
    # Fill color is black, background is white
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save the image
    img.save(filename)
    
    # Get absolute path for user convenience
    full_path = os.path.abspath(filename)
    print(f"✅ Success! QR Code saved to: {full_path}\n")

def main():
    print("=== Custom QR Code Generator ===")
    
    # Get user input
    user_data = input("Enter the URL or text to encode: ").strip()
    
    if not user_data:
        print("❌ Error: You must enter some data to encode.")
        return

    custom_filename = input("Enter a filename (e.g., website_qr.png) or press Enter for default: ").strip()
    
    if custom_filename:
        # Ensure it ends with .png
        if not custom_filename.endswith('.png'):
            custom_filename += '.png'
        generate_qr_code(user_data, custom_filename)
    else:
        generate_qr_code(user_data)

if __name__ == "__main__":
    main()
