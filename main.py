import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageFont

# Global variable to store image path
image_path = None

def upload_image():
    global image_path
    image_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )
    if image_path:
        status_label.config(text="Image uploaded successfully")

def add_watermark():
    if not image_path:
        messagebox.showerror("Error", "Please upload an image first")
        return

    watermark_text = watermark_entry.get()
    if not watermark_text:
        messagebox.showerror("Error", "Enter watermark text")
        return

    image = Image.open(image_path).convert("RGBA")
    txt_layer = Image.new("RGBA", image.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(txt_layer)

    font_size = int(image.size[0] / 15)
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), watermark_text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = image.size[0] - text_width - 20
    y = image.size[1] - text_height - 20

    draw.text((x, y), watermark_text, fill=(255, 255, 255, 120), font=font)

    watermarked = Image.alpha_composite(image, txt_layer)
    save_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png"), ("JPEG Image", "*.jpg")]
    )

    if save_path:
        watermarked.convert("RGB").save(save_path)
        messagebox.showinfo("Success", "Watermark added and image saved")

# GUI setup
root = tk.Tk()
root.title("Image Watermark App")
root.geometry("400x250")

tk.Label(root, text="Image Watermark Tool", font=("Arial", 16)).pack(pady=10)

tk.Button(root, text="Upload Image", command=upload_image).pack(pady=5)

watermark_entry = tk.Entry(root, width=30)
watermark_entry.pack(pady=5)
watermark_entry.insert(0, "Enter watermark text")

tk.Button(root, text="Add Watermark & Save", command=add_watermark).pack(pady=10)

status_label = tk.Label(root, text="", fg="green")
status_label.pack()

root.mainloop()
