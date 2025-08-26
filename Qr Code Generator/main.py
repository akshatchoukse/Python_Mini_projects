import qrcode
from PIL import Image

# Take input from user
link = input("Enter the link to generate QR code: ")

# Create QRCode instance
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

# Add user link
qr.add_data(link)
qr.make(fit=True)

# Generate QR image
img = qr.make_image(fill_color="black", back_color="white")

# Save with dynamic name
filename = "qr_code.png"
img.save(filename)

print(f"✅ QR code generated and saved as {filename}")
