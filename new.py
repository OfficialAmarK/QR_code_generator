#libraries
#1 qrcode
#2 pillow
#step 1: take upi id of the user
#steo 2: payment url and other details
#step 3: qrcode.make  for qrcode generation
#step 4: save the qrcode image
#step 5: show the qrcode image using pilloviewer

import qrcode
upi_id = input("Enter your UPI ID: ")
#upi://pay?pa=upi_id&pn=Amount&cu=CURRENCY&tn=MASSAGE
#pa = upi id in which payment is to be made
#pn = recipaent_name
#am = amount
#cu = currency
#tn = transaction note

#defining payment url upi idies
#you can modify these urls based on your payments apps you want to supports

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

