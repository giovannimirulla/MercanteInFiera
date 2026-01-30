from PIL import Image, ImageOps
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def convert_images_to_pdf(input_folder, output_file, fixed_width):
    # Create a PDF canvas
    c = canvas.Canvas(output_file, pagesize=letter)

    # Fetch all image files from the specified folder
    image_files = [
        f for f in os.listdir(input_folder)
        if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))
    ]

    for img_file in image_files:
        img_path = os.path.join(input_folder, img_file)

        # Open image and resize while maintaining aspect ratio
        img = Image.open(img_path)
        orig_width, orig_height = img.size
        aspect_ratio = orig_width / float(orig_height)
        fixed_height = int(fixed_width / aspect_ratio)

        # Resize the image to the fixed width and calculated height using Lanczos resampling
        img = ImageOps.fit(img, (fixed_width, fixed_height), method=Image.Resampling.LANCZOS)
        img_width, img_height = img.size

        # Calculate offsets for centering the image
        x_offset = (letter[0] - img_width) / 2
        y_offset = (letter[1] - img_height) / 2

        # Add the image to the PDF
        c.drawImage(img_path, x_offset, y_offset, img_width, img_height)

        # Add the image name (without extension) below the image
        img_name = os.path.splitext(img_file)[0]
        title_width = c.stringWidth(img_name.upper(), "Helvetica-Bold", 16)  # Increased font size and made text bold
        title_x_offset = (letter[0] - title_width) / 2
        c.setFont("Helvetica-Bold", 16)  # Set font to bold and increased font size
        c.drawString(title_x_offset, y_offset - 30, img_name.upper())  # Converted text to uppercase

        # Save the current page and start a new one for the next image
        c.showPage()

    # Save the PDF file
    c.save()

# Provide the path to your images folder, specify the output PDF file, and set the fixed width
input_folder = 'images'
output_pdf = 'output.pdf'
fixed_width = 400  # Set your desired fixed width here

convert_images_to_pdf(input_folder, output_pdf, fixed_width)
