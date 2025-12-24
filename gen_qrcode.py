import qrcode

# 1. The URL of your live Streamlit app (Replace with your actual link)
dashboard_url = "https://your-project-demo.streamlit.app"

# 2. Create the QR code instance
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(dashboard_url)
qr.make(fit=True)

# 3. Create an image and save it
img = qr.make_image(fill_color="black", back_color="white")
img.save("appendix_qr_code.png")

print("QR Code generated successfully as 'appendix_qr_code.png'!")