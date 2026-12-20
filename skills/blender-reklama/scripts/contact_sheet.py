"""Склеїти до 15 кадрів в один аркуш із підписами: python contact_sheet.py out.png kadr1.png kadr2.png ..."""
import sys
from PIL import Image, ImageDraw
out, files = sys.argv[1], sys.argv[2:][:15]
w = 640; ims = [Image.open(f).convert('RGB') for f in files]
h = int(w * ims[0].height / ims[0].width); cols = 3 if len(ims) > 4 else 2
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (cols * w, rows * (h + 28)), (20, 20, 20)); d = ImageDraw.Draw(sheet)
for i, (f, im) in enumerate(zip(files, ims)):
    x, y = (i % cols) * w, (i // cols) * (h + 28)
    sheet.paste(im.resize((w, h)), (x, y + 28)); d.text((x + 8, y + 6), f.replace('\\', '/').split('/')[-1], fill=(255, 255, 255))
sheet.save(out); print(out, len(ims), 'кадрів')
