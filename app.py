import qrcode
from PIL import Image

#Defining the URL
url = "https://www.bioxsystems.com"

# Create the QR code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=15,
    border=0,
)

qr.add_data(url)
qr.make(fit=True)

# Create the image
img = qr.make_image(fill_color="black", back_color="white")
img.show()