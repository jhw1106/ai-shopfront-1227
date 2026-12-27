import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 600, 800
SKY = (178, 224, 242)
CREAM = (255, 248, 232)
TEAL = (18, 128, 138)
TEAL_D = (11, 92, 102)
CORAL = (240, 102, 84)
GOLD = (247, 197, 79)
INK = (35, 45, 54)
WHITE = (255, 255, 255)


def font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in names:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    try:
        return ImageFont.load_default(size=size)
    except Exception:
        return ImageFont.load_default()


def centered(draw, xy, text, fnt, fill):
    x, y = xy
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((x - (box[2] - box[0]) / 2, y), text, font=fnt, fill=fill)


def sock(draw, x, y, color, flip=False):
    """One cheerful sock hanging from the line."""
    s = -1 if flip else 1
    # L-shaped sock: leg down, foot turned sideways at the bottom.
    shape = [(-13, 0), (13, 0), (13, 44), (43, 44), (43, 70), (-13, 70)]
    draw.polygon([(x + s * dx, y + dy) for dx, dy in shape], fill=color)
    foot = sorted([x - 13 * s, x + 43 * s])
    draw.ellipse([foot[0], y + 44, foot[1], y + 72], fill=color)
    draw.rectangle([x - 13, y, x + 13, y + 12], fill=WHITE)
    draw.rectangle([x - 13, y + 16, x + 13, y + 22], fill=WHITE)


def bubble(draw, x, y, r):
    draw.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255, 210),
                 width=3)
    draw.ellipse([x - r * 0.45, y - r * 0.55, x - r * 0.1, y - r * 0.2],
                 fill=(255, 255, 255, 190))


def main():
    random.seed(27)
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img, "RGBA")

    # Sun and clouds.
    d.ellipse([478, 34, 566, 122], fill=GOLD)
    for cx, cy, s in [(92, 76, 1.0), (300, 48, 0.75)]:
        for dx, dy, r in [(-38, 8, 26), (0, -6, 34), (40, 8, 26)]:
            d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s,
                       cx + (dx + r) * s, cy + (dy + r) * s],
                      fill=(255, 255, 255, 235))

    # The building IS a washing machine: rounded body, porthole door.
    d.rounded_rectangle([78, 150, 522, 700], radius=46, fill=CREAM,
                        outline=TEAL_D, width=6)
    d.rectangle([78, 150, 522, 238], fill=TEAL)
    d.rounded_rectangle([78, 150, 522, 238], radius=46, outline=TEAL_D, width=6)
    d.rectangle([78, 205, 522, 238], fill=TEAL)

    # Sign on the machine's control panel.
    centered(d, (300, 162), "THE LOST SOCK", font(47, True), WHITE)
    centered(d, (300, 214), "LAUNDRY  •  WE FIND ITS MATE", font(19, True), GOLD)
    # Control dial and buttons.
    d.ellipse([104, 256, 156, 308], fill=WHITE, outline=TEAL_D, width=4)
    d.line([(130, 282), (146, 264)], fill=CORAL, width=6)
    for i, col in enumerate([CORAL, GOLD, TEAL]):
        x = 428 + i * 34
        d.ellipse([x, 266, x + 22, 288], fill=col, outline=TEAL_D, width=3)

    # Sock washing line across the front.
    d.arc([96, 300, 504, 392], start=8, end=172, fill=INK, width=3)
    sock(d, 150, 338, CORAL)
    sock(d, 238, 356, GOLD, flip=True)
    sock(d, 338, 360, TEAL)
    sock(d, 438, 340, (150, 110, 210), flip=True)
    for x, y in [(150, 330), (238, 348), (338, 352), (438, 332)]:
        d.rectangle([x - 4, y - 12, x + 4, y + 8], fill=(150, 105, 60))

    # Porthole door with swirling laundry inside.
    d.ellipse([168, 438, 432, 700], fill=TEAL_D)
    d.ellipse([188, 458, 412, 680], fill=(196, 236, 244))
    for i in range(26):
        ang = i * 2.4
        rad = 18 + i * 3.4
        x = 300 + rad * math.cos(ang)
        y = 570 + rad * math.sin(ang) * 0.92
        r = 13 + (i % 4) * 5
        col = [CORAL, GOLD, TEAL, WHITE][i % 4]
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (215,))
    for _ in range(16):
        x = random.uniform(215, 385)
        y = random.uniform(485, 655)
        if (x - 300) ** 2 + (y - 570) ** 2 < 100 ** 2:
            bubble(d, x, y, random.uniform(6, 15))
    # Door handle and number plate.
    d.rounded_rectangle([404, 548, 438, 592], radius=12, fill=GOLD,
                        outline=TEAL_D, width=4)
    d.rounded_rectangle([96, 560, 158, 632], radius=12, fill=CORAL,
                        outline=WHITE, width=4)
    centered(d, (127, 574), "27", font(42, True), WHITE)

    # Side windows showing folded towels.
    for x0 in (96,):
        d.rounded_rectangle([x0, 452, x0 + 52, 540], radius=10,
                            fill=(214, 242, 248), outline=TEAL_D, width=4)
        for i, col in enumerate([CORAL, GOLD, TEAL]):
            y = 462 + i * 25
            d.rounded_rectangle([x0 + 7, y, x0 + 45, y + 19], radius=7, fill=col)

    # A little OPEN sign swinging by the porthole.
    d.line([(452, 452), (478, 486)], fill=INK, width=3)
    d.line([(520, 452), (494, 486)], fill=INK, width=3)
    d.rounded_rectangle([440, 486, 532, 530], radius=10, fill=WHITE,
                        outline=CORAL, width=4)
    centered(d, (486, 496), "OPEN", font(26, True), CORAL)

    # Pavement, puddle of bubbles, and a welcome mat.
    d.rectangle([0, 700, W, H], fill=(176, 178, 184))
    for x in range(0, W, 100):
        d.line([(x, 700), (x - 28, H)], fill=(150, 152, 160), width=4)
    d.line([(0, 750), (W, 750)], fill=(150, 152, 160), width=4)
    d.polygon([(228, 706), (372, 706), (396, 742), (204, 742)], fill=CORAL)
    centered(d, (300, 712), "MATES FOUND DAILY", font(17, True), WHITE)
    for x, y, r in [(108, 742, 17), (142, 758, 12), (470, 748, 15),
                    (500, 764, 10), (84, 772, 9)]:
        bubble(d, x, y, r)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
