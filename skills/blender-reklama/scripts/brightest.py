"""Де найяскравіше місце кадру: python brightest.py kadr.png  → координати і частка кадру."""
import sys
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert('L').filter(ImageFilter.GaussianBlur(8))
px = im.load(); W, H = im.size
v, x, y = max((px[i, j], i, j) for i in range(0, W, 4) for j in range(0, H, 4))
print(f'найяскравіше: x={x} y={y} ({x/W:.0%} по ширині, {y/H:.0%} по висоті), яскравість {v}/255')
print('Перевір: ця точка на товарі? Якщо ні — приглуш те, що там світиться.')
