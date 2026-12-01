#!/usr/bin/env python3
"""Echoes link-preview banner (2400x1256, as img/social-banner.jpg): Studio's session with the on-screen
keyboard and the Pedalboard floating over it. Shots: logic-linux tool/smoke.sh site-session, site-pedalboard,
site-banner-keys (SMOKE_SITE=1)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SHOTS = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = sys.argv[2] if len(sys.argv) > 2 else "img/echoes-social-banner.jpg"
W, H = 2400, 1256
TEAL = (108, 199, 187)
UB = "/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"

def font(size, weight=700):
    f = ImageFont.truetype(UB, size)
    try:
        f.set_variation_by_axes([100, weight])
    except Exception:
        pass
    return f

# background: near-black, teal glow rising from the bottom
bg = Image.new("RGB", (W, H), (8, 10, 11))
glow = Image.new("L", (W, H), 0)
ImageDraw.Draw(glow).ellipse((-300, 380, W + 300, H + 900), fill=255)
glow = glow.filter(ImageFilter.GaussianBlur(260))
bg.paste(Image.new("RGB", (W, H), (14, 62, 60)), (0, 0), glow)
d = ImageDraw.Draw(bg)

def centered(y, text, f, fill):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)

# brand line with the icon
icon = Image.open(SHOTS + "/echoes-icon.png").convert("RGBA").resize((96, 96), Image.LANCZOS)
f1 = font(78, 500)
t1 = "Echoes Pro Studio"
tw = d.textlength(t1, font=f1)
x0 = (W - (96 + 24 + tw)) / 2
bg.paste(icon, (int(x0), 60), icon)
d.text((x0 + 120, 64), t1, font=f1, fill=TEAL)
# headline
f2 = font(150, 700)
a, b = "Now that’s ", "logical."
wa, wb = d.textlength(a, font=f2), d.textlength(b, font=f2)
x = (W - wa - wb) / 2
d.text((x, 170), a, font=f2, fill=(244, 244, 246))
d.text((x + wa, 170), b, font=f2, fill=TEAL)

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

# the session window (toast at the bottom covered by the keyboard)
s = Image.open(SHOTS + "/site-session.png")
s = s.crop((0, 0, s.width, 690))   # (stops above the footer)
sw = 1500
s = s.resize((sw, round(s.height * sw / s.width)), Image.LANCZOS)
sx, sy = 340, 390
shadowed(s, (sx, sy))
# Pedalboard window
p = Image.open(SHOTS + "/site-pedalboard.png").crop((16, 28, 1056, 700))
p = p.resize((round(p.width * 0.98), round(p.height * 0.98)), Image.LANCZOS)
shadowed(p, (W - p.width - 70, 470))
# Musical Typing keyboard
k = Image.open(SHOTS + "/site-banner-keys.png").crop((16, 28, 720, 339))
k = k.resize((round(k.width * 1.15), round(k.height * 1.15)), Image.LANCZOS)
shadowed(k, (90, 760))

# footer
f3 = font(46, 400)
foot = "Open, edit and save .logicx · .band   —   Linux · Windows · macOS · Free"
fw = d.textlength(foot, font=f3)
y = H - 90
centered(y, foot, f3, (205, 210, 212))
bg.save(OUT, quality=90)
print(OUT)
