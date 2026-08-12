import qrcode
from PIL import Image

def generar_qr_con_logo(url, ruta_logo, nombre_salida="qr_salida.png"):
    # Configuración del QR con alto nivel de corrección de errores (H)
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    # Generar la imagen del QR
    qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

    # Cargar y ajustar el tamaño del logo al 25% del código QR
    logo = Image.open(ruta_logo)
    tamano_logo = qr_img.size[0] // 4
    logo = logo.resize((tamano_logo, tamano_logo), Image.Resampling.LANCZOS)

    # Calcular la posición central
    posicion = ((qr_img.size[0] - tamano_logo) // 2, (qr_img.size[1] - tamano_logo) // 2)
    qr_img.paste(logo, posicion, mask=logo if logo.mode == 'RGBA' else None)

    qr_img.save(nombre_salida)

# Uso:
generar_qr_con_logo("https://tusitio.com", "./IMG/tu_logo.png", "./QR/mi_qr.png")

# Ejemplo de uso:
# generar_qr_con_logo("https://tusitio.com", "./IMG/tu_logo.png", "./QR/mi_qr.png")