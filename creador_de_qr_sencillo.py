import qrcode

# Reemplaza con la dirección deseada
url = "https://ejemplo.com"

qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)
qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("./QR/codigo_qr.png")