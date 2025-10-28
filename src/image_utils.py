from PIL import Image, ImageDraw, ImageFont
import os

def create_placeholder_image(color, text, size=(512, 512)):
    """Creates a simple colored image with a text overlay."""
    try:
        img = Image.new('RGB', size, color=color)
        d = ImageDraw.Draw(img)
        
        # Try to use a common font, or default if not found
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", 30)
        except IOError:
            font = ImageFont.load_default()

        # Center the text
        bbox = d.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (size[0] - text_width) / 2
        y = (size[1] - text_height) / 2
        
        d.text((x, y), text, fill=(255, 255, 255), font=font)
        return img
    except Exception as e:
        print(f"Error creating placeholder image: {e}")
        # Fallback to a plain image if PIL fails
        return Image.new('RGB', size, color=color)

def save_image(img, path):
    """Saves the PIL image to the specified path, ensuring the directory exists."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    print(f"Saving image to: {path}")
    img.save(path)
