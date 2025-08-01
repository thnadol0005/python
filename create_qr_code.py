import tkinter as tk
from tkinter import messagebox, filedialog, ttk
from PIL import Image, ImageTk
import qrcode

qr_img = None  # เก็บภาพล่าสุดเพี่อใช้ดอน save

def generate_qr():
    global qr_img
    data = entry.get()
    size = int(size_var.get())
    if not data:
        messagebox.showwarning("แจ้งเตือน", "กรุณากรอกข้อมูลสำหรับ QR Code")
        return
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").resize((size, size))
    qr_img = ImageTk.PhotoImage(img)
    qr_label.config(image=qr_img)
    qr_label.image = qr_img

def save_qr():
    global qr_img
    if qr_img is None:
        messagebox.showwarning("แจ้งเตือน", "กรุณาสร้าง QR Code ก่อนบันทึก")
        return

    file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                             filetypes=[("PNG files", "*.png")])
    if file_path:
        img = qr_img._PhotoImage__photo  # ดึง tk code แล้ว save เป็น .png
        img.write(file_path, format="png")
        messagebox.showinfo("สำเร็จ", f"บันทึก QR Code ที่ {file_path}")

# สร้างหน้าต่างหลัก
app = tk.Tk()
app.title("ตัวสร้าง QR Code (QR Code Generator)")
app.geometry("400x500")
app.configure(bg="#f0f0f0")

# หัวเรื่อง
title_label = tk.Label(app, text="ตัวสร้างคิวอาร์โค้ด (QR Code)", font=("Helvetica", 17), bg="#f0f0f0")
title_label.pack(pady=10)

# กล่องกรอกข้อความ
entry_text = tk.StringVar()
entry = tk.Entry(app, textvariable=entry_text, font=("Helvetica", 12))
entry.pack(pady=10, ipadx=10, ipady=5)

# เลือกขนาด
size_label = tk.Label(app, text="เลือกขนาด (พิกเซล)", font=("Helvetica", 12), bg="#f0f0f0")
size_label.pack(pady=(10, 0))

size_var = tk.IntVar(value=300)
size_combo = ttk.Combobox(app, textvariable=size_var, values=[150, 200, 300, 400, 500], state="readonly", font=("Helvetica", 12))
size_combo.pack(pady=5)

# ปุ่มสร้าง QR
btn_generate = tk.Button(app, text="สร้าง QR", command=generate_qr,
                         bg="#4caf50", fg="white", font=("Helvetica", 12))
btn_generate.pack(pady=15)

# แสดงภาพ QR
qr_label = tk.Label(app, bg="#f0f0f0")
qr_label.pack(pady=10)

# ปุ่มบันทึก
btn_save = tk.Button(app, text="บันทึกภาพ", command=save_qr,
                     bg="#d32f2f", fg="white", font=("Helvetica", 12))
btn_save.pack(pady=10)

app.mainloop()
