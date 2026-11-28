import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

out = os.path.join(os.path.dirname(__file__), '..', 'icons')
os.makedirs(out, exist_ok=True)

FONT = r'C:/Windows/Fonts/arialbd.ttf'
CYAN = (0, 240, 255, 255)


def draw(size):
    s = size * 4
    img = Image.new('RGBA', (s, s), (7, 11, 26, 255))

    # هالة نيون خلف الشعار
    halo = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    p = s // 7
    hd.rounded_rectangle((p, p, s - p, s - p), radius=s // 6, fill=(0, 240, 255, 80))
    halo = halo.filter(ImageFilter.GaussianBlur(s // 12))
    img = Image.alpha_composite(img, halo)

    d = ImageDraw.Draw(img)
    p = s // 8
    d.rounded_rectangle(
        (p, p, s - p, s - p), radius=s // 6,
        fill=(10, 20, 40, 255), outline=(0, 240, 255, 190), width=max(2, s // 128)
    )

    try:
        font = ImageFont.truetype(FONT, s // 2)
    except Exception:
        font = ImageFont.load_default()

    text = 'Z'
    box = d.textbbox((0, 0), text, font=font)
    x = (s - (box[2] - box[0])) // 2 - box[0]
    y = (s - (box[3] - box[1])) // 2 - box[1]

    # طبقات التوهج
    for blur, alpha in ((s // 18, 95), (s // 36, 165)):
        layer = Image.new('RGBA', (s, s), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.text((x, y), text, font=font, fill=(0, 240, 255, alpha))
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
        img = Image.alpha_composite(img, layer)

    # النص الساطع
    d = ImageDraw.Draw(img)
    d.text((x, y), text, font=font, fill=(230, 254, 255, 255))
    return img.resize((size, size), Image.LANCZOS).convert('RGB')


for s in (192, 512):
    draw(s).save(os.path.join(out, f'icon-{s}.png'))
print('done')
