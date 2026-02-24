# Custom QR Code Generator

A lightweight, efficient Command Line Interface (CLI) application built in Python that dynamically generates high-resolution, scannable QR codes from user-provided URLs or text strings. This project demonstrates working with third-party APIs, image processing libraries, and automated file generation.

## Features
* **Dynamic Encoding:** Instantly converts any valid text string or URL into a machine-readable matrix barcode.
* **High Error Correction:** Implements Level H (High) error correction, allowing the QR code to remain scannable even if up to 30% of the image is obscured or damaged.
* **Custom Output:** Allows users to define custom filenames for their generated assets to maintain organized file structures.
* **Image Processing:** Utilizes the `Pillow` library under the hood to render and export crisp `.png` image files.

## Tech Stack
* **Python 3.x**
* **qrcode** (Matrix barcode generation)
* **Pillow** (Python Imaging Library for saving `.png` files)

## Installation & Setup

1. Clone the repository to your local machine:
   ```bash
   git clone [https://github.com/NikhilBhima-24/custom-qr-generator.git](https://github.com/NikhilBhima-24/custom-qr-generator.git)
   cd custom-qr-generator
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Execute the script directly from your terminal. You will be prompted to enter the data you want to encode and an optional filename.

```bash
python qr_generator.py
```

### Example Workflow
1. **Prompt 1:** `Enter the URL or text to encode:` -> User enters `https://github.com/NikhilBhima-24`
2. **Prompt 2:** `Enter a filename:` -> User enters `github_profile`
3. **Output:** A file named `github_profile.png` is generated in the root directory containing the scannable QR code.
