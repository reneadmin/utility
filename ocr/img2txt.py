import pytesseract
from PIL import Image
import numpy as np
import os
pytesseract.pytesseract.tesseract_cmd = '/opt/homebrew/bin/tesseract'

SCANDIR = "caico_examen_20250709"

file_list = os.listdir(SCANDIR)
sorted_file_list= sorted(file_list)
def export_text(f):
    print("_"*200)
    print(f)
    print(pytesseract.image_to_string(Image.open(f"./{SCANDIR}/{f}")))
    return

[export_text(f) for f in sorted_file_list]
