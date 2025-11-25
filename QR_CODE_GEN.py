import qrcode
upi_id = input("Enter your UPI ID: ")

#makaing payment urls for different payment apps
phonepe_url = f"upi://pay?pa={upi_id}&pn=recipant%20Name&mc=1234"
googlepe_url = f"upi://pay?pa={upi_id}&pn=recipant%20Name&mc=1234"
paytm_url = f"upi://pay?pa={upi_id}&pn=recipant%20Name&mc=1234"

#create qr codes for each payment apps 
phonepe_qr = qrcode.make(phonepe_url)
googlepe_qr = qrcode.make(googlepe_url)
paytm_qr = qrcode.make(paytm_url)

#save the qr codes as images
phonepe_qr.save("phonepe_qr.png")
googlepe_qr.save("googlepe_qr.png")
paytm_qr.save("paytm_qr.png")

#display the qr codes using pillow viewer
from PIL import Image
phonepe_qr.show()
googlepe_qr.show()
paytm_qr.show()

