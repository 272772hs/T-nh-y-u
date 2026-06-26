from PIL import Image, ImageDraw, ImageFilter
import random, math, os

W = H = 600
img = Image.new("RGB", (W, H), (255, 232, 240))
draw = ImageDraw.Draw(img)

for y in range(H):
    t = y / H
    r = int(255 * (1 - t) + 255 * t)
    g = int(220 * (1 - t) + 200 * t)
    b = int(225 * (1 - t) + 210 * t)
    draw.line([(0, y), (W, y)], fill=(r, g, b))

random.seed(7)
for _ in range(80):
    cx = random.randint(0, W)
    cy = random.randint(0, H)
    r = random.randint(4, 18)
    a = random.randint(40, 120)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 200, 220, a))

def heart(d, cx, cy, size, color):
    s = size
    pts = []
    for t in range(0, 361):
        rad = math.radians(t)
        x = 16 * math.sin(rad) ** 3
        y = -(13 * math.cos(rad) - 5 * math.cos(2 * rad) - 2 * math.cos(3 * rad) - math.cos(4 * rad))
        pts.append((cx + x * s / 16, cy + y * s / 16))
    d.polygon(pts, fill=color)

heart(draw, 180, 470, 18, (240, 111, 148))
heart(draw, 420, 470, 14, (240, 111, 148))
heart(draw, 150, 200, 12, (255, 255, 255))
heart(draw, 460, 230, 10, (255, 255, 255))

shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.ellipse([165, 130, 435, 470], fill=(120, 60, 80, 90))
shadow = shadow.filter(ImageFilter.GaussianBlur(18))
img.paste(shadow, (0, 0), shadow)

fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fgd = ImageDraw.Draw(fg)
fgd.ellipse([150, 100, 450, 470], fill=(255, 245, 250, 255))
img.paste(fg, (0, 0), fg)

def person(d, cx, head_y, body_color, hair_color, skin):
    d.ellipse([cx - 55, head_y - 55, cx + 55, head_y + 55], fill=skin)
    d.ellipse([cx - 60, head_y - 70, cx + 60, head_y - 5], fill=hair_color)
    d.rectangle([cx - 75, head_y + 45, cx + 75, head_y + 320], fill=body_color, outline=(0, 0, 0, 0))
    d.ellipse([cx - 18, head_y - 10, cx + 18, head_y + 26], fill=skin)

person(draw, 230, 240, (255, 170, 200), (60, 35, 30), (255, 218, 190))
person(draw, 370, 240, (170, 200, 255), (40, 30, 25), (255, 218, 190))

draw.line([(290, 280), (320, 300)], fill=(255, 150, 180), width=14)
draw.line([(300, 290), (310, 300)], fill=(255, 150, 180), width=14)

draw.text((180, 510), "An & Em", fill=(220, 100, 140))

out = os.path.join(os.path.dirname(__file__), "couple.jpg")
img.save(out, "JPEG", quality=92)
print("saved:", out)
