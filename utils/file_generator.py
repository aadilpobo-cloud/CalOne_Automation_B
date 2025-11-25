import tempfile
from PIL import Image

def generate_temp_image_file():
    img = Image.new("RGB", (100, 100), color="blue")
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    img.save(temp_file.name)
    return temp_file.name
