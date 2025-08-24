from fpdf import FPDF
from PIL import Image, ImageDraw, ImageFont
import os

# ساخت PDF ساده با fpdf
def create_test_pdf(filename="test_files/test_thesis.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Test Thesis PDF", ln=True, align="L")
    pdf.cell(200, 10, txt="This is a sample PDF for testing the thesis system.", ln=True, align="L")
    pdf.output(filename)
    print(f"PDF created: {filename}")

# ساخت JPG ساده (جلد فارسی و انگلیسی)
def create_test_jpg(filename, text):
    img = Image.new('RGB', (400, 600), color='white')
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
    draw.text((50, 100), text, fill='black', font=font)
    img.save(filename, 'JPEG', quality=95)
    print(f"JPG created: {filename}")

# ساخت فایل‌ها در پوشه test_files
os.makedirs("test_files", exist_ok=True)
create_test_pdf("test_files/test_thesis.pdf")
create_test_jpg("test_files/cover_fa.jpg", "جلد فارسی - تست")
create_test_jpg("test_files/cover_en.jpg", "English Cover - Test")