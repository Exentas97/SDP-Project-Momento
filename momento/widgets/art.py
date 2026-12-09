"""Small drawn pictures made with Pillow, used on the login screen."""
from PIL import Image, ImageDraw


def _gradient(size, top, bottom):
    w, h = size
    img = Image.new("RGB", size, top)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(h - 1, 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(0, y), (w, y)], fill=color)
    return img


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def make_scene(kind, size=(800, 560)):
    """Draw a simple picture. kind: beach, hills, night, party, city, rain, books, garden."""
    w, h = size
    if kind == "beach":
        img = _gradient(size, _hex("#F7A77F"), _hex("#FBD3A0"))
        d = ImageDraw.Draw(img)
        d.ellipse([w * .62, h * .18, w * .78, h * .18 + w * .16], fill=_hex("#FFE39A"))
        d.rectangle([0, h * .58, w, h * .8], fill=_hex("#3F7FB5"))
        for i in range(6):
            y = h * .62 + i * h * .03
            d.line([(w * .1 + i * 40, y), (w * .3 + i * 40, y)], fill=_hex("#7FB0D8"), width=3)
        d.polygon([(0, h * .8), (w, h * .74), (w, h), (0, h)], fill=_hex("#F1D7A6"))
    elif kind == "hills":
        img = _gradient(size, _hex("#BFE2F4"), _hex("#E8F5FB"))
        d = ImageDraw.Draw(img)
        d.ellipse([w * .15, h * .14, w * .25, h * .14 + w * .1], fill=_hex("#FFF3B8"))
        d.polygon([(0, h * .7), (w * .3, h * .35), (w * .6, h * .7)], fill=_hex("#6E9C84"))
        d.polygon([(w * .35, h * .75), (w * .7, h * .3), (w, h * .65), (w, h * .75)], fill=_hex("#4C8A62"))
        d.rectangle([0, h * .7, w, h], fill=_hex("#5C9A6A"))
    elif kind == "night":
        img = _gradient(size, _hex("#151833"), _hex("#2B2F63"))
        d = ImageDraw.Draw(img)
        seed = 7
        for _ in range(60):
            seed = seed * 16807 % 2147483647
            x = seed % w
            seed = seed * 16807 % 2147483647
            y = seed % int(h * .7)
            d.ellipse([x, y, x + 3, y + 3], fill=(255, 255, 255))
        d.ellipse([w * .68, h * .15, w * .8, h * .15 + w * .12], fill=_hex("#F4F1D0"))
        d.rectangle([0, h * .78, w, h], fill=_hex("#10122A"))
    elif kind == "party":
        img = _gradient(size, _hex("#F7B8C6"), _hex("#F2C46A"))
        d = ImageDraw.Draw(img)
        colors = [_hex("#FFFFFF"), _hex("#D43F58"), _hex("#2D6AA3")]
        for i in range(0, w, 46):
            for j in range(0, h, 46):
                c = colors[(i // 46 + j // 46) % 3]
                d.ellipse([i + 10, j + 10, i + 22, j + 22], fill=c)
        d.rectangle([w * .35, h * .55, w * .65, h * .85], fill=_hex("#FFFFFF"))
        d.rectangle([w * .35, h * .55, w * .65, h * .62], fill=_hex("#D43F58"))
        for k in range(3):
            x = w * (.42 + k * .08)
            d.rectangle([x, h * .44, x + 8, h * .55], fill=_hex("#2D6AA3"))
            d.ellipse([x - 3, h * .39, x + 11, h * .45], fill=_hex("#F2B134"))
    elif kind == "city":
        img = _gradient(size, _hex("#F4DCB6"), _hex("#E9C28F"))
        d = ImageDraw.Draw(img)
        x = 0
        heights = [.45, .3, .55, .38, .5, .28, .42]
        tones = ["#8A6F55", "#A6896C", "#7A6048"]
        for i, hh in enumerate(heights):
            bw = w / len(heights)
            d.rectangle([x, h * hh, x + bw - 6, h], fill=_hex(tones[i % 3]))
            for wy in range(int(h * hh) + 14, h - 20, 28):
                d.rectangle([x + 12, wy, x + 22, wy + 12], fill=_hex("#F7E3B5"))
            x += bw
    elif kind == "rain":
        img = _gradient(size, _hex("#8DA6BF"), _hex("#B8C9D9"))
        d = ImageDraw.Draw(img)
        for i in range(-h, w, 22):
            d.line([(i, 0), (i + h * .35, h)], fill=_hex("#D6E2EE"), width=2)
        d.rectangle([0, h * .85, w, h], fill=_hex("#5E7790"))
    elif kind == "books":
        img = _gradient(size, _hex("#EFE3D0"), _hex("#E2CFB0"))
        d = ImageDraw.Draw(img)
        x = w * .08
        spines = ["#D43F58", "#2D6AA3", "#F2B134", "#1D7A46", "#7A6048", "#C0334B", "#5A6C9E"]
        for i, c in enumerate(spines * 2):
            bw = w * .05 + (i % 3) * 6
            top = h * (.3 + (i % 4) * .04)
            d.rectangle([x, top, x + bw, h * .8], fill=_hex(c))
            x += bw + 4
        d.rectangle([0, h * .8, w, h * .84], fill=_hex("#8A6F55"))
    else:  # garden
        img = _gradient(size, _hex("#DDF1E4"), _hex("#B9E0C6"))
        d = ImageDraw.Draw(img)
        for i in range(9):
            cx = w * (.08 + i * .11)
            d.line([(cx, h), (cx, h * .55)], fill=_hex("#3F7D55"), width=5)
            petal = ["#D43F58", "#F2B134", "#FFFFFF"][i % 3]
            d.ellipse([cx - 22, h * .48, cx + 22, h * .48 + 44], fill=_hex(petal))
            d.ellipse([cx - 7, h * .48 + 15, cx + 7, h * .48 + 29], fill=_hex("#8A5A00"))
    return img

