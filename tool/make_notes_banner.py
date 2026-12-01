#!/usr/bin/env python3
"""Bramble Notes link-preview banner (2400x1256, as img/social-banner.jpg): the desktop app with the
Android app's note beside it. Shots: img/notes/hero.jpg, img/notes/phone-note.jpg."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = sys.argv[1] if len(sys.argv) > 1 else "img/notes-social-banner.jpg"
W, H = 2400, 1256
GOLD = (245, 197, 24)
UB = "/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"

def font(size, weight=700):
    f = ImageFont.truetype(UB, size)
    try:
        f.set_variation_by_axes([100, weight])
    except Exception:
        pass
    return f

# background: near-black, warm gold glow rising from the bottom
bg = Image.new("RGB", (W, H), (10, 9, 8))
glow = Image.new("L", (W, H), 0)
ImageDraw.Draw(glow).ellipse((-300, 380, W + 300, H + 900), fill=255)
glow = glow.filter(ImageFilter.GaussianBlur(260))
bg.paste(Image.new("RGB", (W, H), (70, 54, 12)), (0, 0), glow)
d = ImageDraw.Draw(bg)

def centered(y, text, f, fill):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)

icon = Image.open("img/notes.png").convert("RGBA").resize((96, 96), Image.LANCZOS)
f1 = font(78, 500)
t1 = "Bramble Notes"
tw = d.textlength(t1, font=f1)
x0 = (W - (96 + 24 + tw)) / 2
bg.paste(icon, (int(x0), 60), icon)
d.text((x0 + 120, 64), t1, font=f1, fill=GOLD)
f2 = font(124, 700)
parts = [("Your notes, ", (244, 244, 246)), ("everywhere", GOLD), (" you write.", (244, 244, 246))]
x = (W - sum(d.textlength(t, font=f2) for t, _ in parts)) / 2
for t, c in parts:
    d.text((x, 185), t, font=f2, fill=c)
    x += d.textlength(t, font=f2)

def shadowed(img, pos, radius=18, blur=30):
    """Pastes a window with rounded corners and a soft drop shadow."""
    img = img.convert("RGBA")
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, img.width - 1, img.height - 1), radius, fill=255)
    sh = Image.new("RGBA", (img.width + blur * 4, img.height + blur * 4), (0, 0, 0, 0))
    sm = Image.new("L", sh.size, 0)
    sm.paste(m, (blur * 2, blur * 2 + 14))
    sh.putalpha(sm.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * 0.75))
    bg.paste(sh, (pos[0] - blur * 2, pos[1] - blur * 2), sh)
    bg.paste(img, pos, m)
    ImageDraw.Draw(bg).rounded_rectangle((pos[0], pos[1], pos[0] + img.width - 1, pos[1] + img.height - 1), radius, outline=(90, 94, 100), width=2)

# the desktop app
s = Image.open("img/notes/hero.jpg").crop((0, 0, 1600, 960))
sw = 1500
s = s.resize((sw, round(s.height * sw / s.width)), Image.LANCZOS)
s = s.crop((0, 0, s.width, 720))
shadowed(s, (300, 390))
# the Android app, as a phone
p = Image.open("img/notes/phone-note.jpg").crop((0, 0, 720, 1380))
p = p.resize((round(p.width * 0.52), round(p.height * 0.52)), Image.LANCZOS)
frame = Image.new("RGBA", (p.width + 28, p.height + 28), (22, 22, 24, 255))
frame.paste(p, (14, 14))
shadowed(frame, (W - frame.width - 170, 400), radius=44)

f3 = font(46, 400)
centered(H - 90, "Opens your Apple Notes library \u00b7 WebDAV sync   \u2014   Linux \u00b7 Windows \u00b7 macOS \u00b7 Android", f3, (215, 210, 200))
bg.save(OUT, quality=90)
print(OUT)
