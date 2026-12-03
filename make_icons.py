# Draws the Azouma icon (cloche on terracotta). Usage: python3 make_icons.py android_res_dir desktop_png
import sys, os
from PIL import Image, ImageDraw
def icon(n, round_=False, pad=1.0):
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if round_: d.ellipse([0, 0, n - 1, n - 1], fill="#c94420")
    else: d.rounded_rectangle([0, 0, n - 1, n - 1], radius=int(n * .22), fill="#c94420")
    s = n / 512 * pad
    P = lambda x, y: (n / 2 + (x - 256) * s, n / 2 + (y - 256) * s)
    d.pieslice([*P(116, 150), *P(396, 430)], 180, 360, fill="white")
    d.rectangle([*P(116, 290), *P(396, 308)], fill="white")
    d.ellipse([*P(240, 118), *P(272, 150)], fill="white")
    d.rounded_rectangle([*P(90, 318), *P(422, 350)], radius=max(1, int(16 * s)), fill="white")
    return im
res = sys.argv[1]
for name, px in [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]:
    d = os.path.join(res, "mipmap-" + name); os.makedirs(d, exist_ok=True)
    icon(px).save(os.path.join(d, "ic_launcher.png")); icon(px, True).save(os.path.join(d, "ic_launcher_round.png")); icon(px).save(os.path.join(d, "ic_launcher_foreground.png"))
if len(sys.argv) > 2:
    icon(512).save(sys.argv[2]); icon(256).save(sys.argv[2].replace(".png", ".ico"), sizes=[(256, 256), (64, 64), (32, 32), (16, 16)])
