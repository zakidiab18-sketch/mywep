import qrcode

# حط الرابط الكامل للـ index.html اللي رافعو على موقعك
url = "http://localhost/primer.html"


# توليد الكيو آر
img = qrcode.make(url)


# حفظ الصورة
img.save("qr_index.png")

print("تم إنشاء الكيو آر: qr_index.png")
