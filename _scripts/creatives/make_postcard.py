#!/usr/bin/env python3
"""Make a branded "postcard": one image, one question headline, the mark and a short link.

  python3 _scripts/creatives/make_postcard.py --image photo.jpg --kicker "UK CBAM" \
      --headline "From 1 January, will your next load of steel carry a carbon bill?" \
      --sub "The 2027 CBAM horizon: what changes for Northern Ireland's goods" \
      --link robertjpark.co.uk/go/cbam2027 --credit "Image: AI-generated (Figma)" --out assets/postcards/cbam-2027

Each postcard carries the branded circular QR code (brand_qr.py) for the link, checked before saving.
Writes <out>-1080x1350.jpg (portrait feed) and <out>-1200x627.jpg (landscape / link share).
Added 29 November 2026 (Marketing, Branding and Creatives chat).
"""
import argparse, os, sys, textwrap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand_qr
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RED, INK, WHITE, SOFT = (166, 28, 28), (26, 26, 26), (255, 255, 255), (205, 200, 198)
SANS = "/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf"
if not os.path.exists(SANS):
    SANS = os.path.join(ROOT, "assets/fonts/source-sans-3.woff")


def font(size, weight=700):
    f = ImageFont.truetype(SANS, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def fit(text, width, sizes, max_lines, weight=700):
    for s in sizes:
        f = font(s, weight)
        avg = f.getlength("abcdefghijklmnopqrstuvwxyz ") / 27
        lines = textwrap.wrap(text, max(8, int(width / avg)))
        if len(lines) <= max_lines and all(f.getlength(l) <= width for l in lines):
            return f, s, lines
    f = font(sizes[-1], weight)
    avg = f.getlength("abcdefghijklmnopqrstuvwxyz ") / 27
    return f, sizes[-1], textwrap.wrap(text, max(8, int(width / avg)))[:max_lines]


def panel(c, box, a):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(c)
    d.rectangle(box, fill=INK)
    d.rectangle([x0, y0, x0 + 12, y1], fill=RED)
    pad = 56 if (x1 - x0) > 700 else 48
    tx, tw, y = x0 + pad, (x1 - x0) - pad * 2, y0 + 44
    d.text((tx, y), a.kicker.upper(), font=font(26, 700), fill=(232, 112, 112)); y += 46
    f, s, lines = fit(a.headline, tw, [64, 58, 54, 50, 46, 42, 38], 4)
    for l in lines:
        d.text((tx, y), l, font=f, fill=WHITE); y += int(s * 1.1)
    y += 14
    max_sub = 2 if (x1 - x0) > 700 else 1
    fs, ss, sl = fit(a.sub, tw, [28, 26, 24], 99, 500)
    if len(sl) > max_sub:   # never cut the subtitle mid-sentence; leave it out instead
        sl = []
    for l in sl:
        d.text((tx, y), l, font=fs, fill=SOFT); y += int(ss * 1.25)
    logo = Image.open(os.path.join(ROOT, "assets/brand/logo-reverse.png")).convert("RGBA")
    logo.thumbnail((300, 82), Image.LANCZOS)
    c.paste(logo, (tx, y1 - logo.height - 40), logo)
    # link on its own line above the logo; branded circular QR to the right, in line with the logo
    lf = font(26 if (x1 - x0) < 800 else 28, 700)
    d.text((tx, y1 - 40 - logo.height - 46), a.link, font=lf, fill=WHITE)
    qsize = 210 if (x1 - x0) > 800 else 170
    qr = brand_qr.render(a.url, qsize, on_dark=True)
    if not brand_qr.check(qr, a.url):
        raise SystemExit("QR check failed for " + a.url)
    qy = min(y1 - 40 - logo.height // 2 - qsize // 2, y1 - qsize - 22)
    c.paste(qr, (x1 - pad - qsize + 10, qy), qr)


def make(a):
    img = Image.open(a.image).convert("RGB")
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    # Portrait 1080x1350: photo on top, panel below
    W, H, ph = 1080, 1350, 760
    c = Image.new("RGB", (W, H), INK)
    c.paste(ImageOps.fit(img, (W, ph), Image.LANCZOS, centering=(0.5, a.focus)), (0, 0))
    panel(c, (0, ph, W, H), a)
    if a.credit:
        ImageDraw.Draw(c).text((W - 20 - font(18, 500).getlength(a.credit), ph - 30), a.credit, font=font(18, 500), fill=(240, 240, 240))
    c.save(a.out + "-1080x1350.jpg", "JPEG", quality=86, optimize=True, progressive=True)
    # Landscape 1200x627: photo left, panel right
    W, H, pw = 1200, 627, 520
    c = Image.new("RGB", (W, H), INK)
    c.paste(ImageOps.fit(img, (pw, H), Image.LANCZOS, centering=(0.5, a.focus)), (0, 0))
    panel(c, (pw, 0, W, H), a)
    if a.credit:
        ImageDraw.Draw(c).text((14, H - 28), a.credit, font=font(16, 500), fill=(240, 240, 240))
    c.save(a.out + "-1200x627.jpg", "JPEG", quality=86, optimize=True, progressive=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("image", "kicker", "headline", "sub", "link", "out"):
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--url", help="full address for the QR code (default: https:// + --link)")
    ap.add_argument("--credit", default="Image: AI-generated (Figma)")
    ap.add_argument("--focus", type=float, default=0.5, help="vertical crop centre, 0 top to 1 bottom")
    args = ap.parse_args()
    args.url = args.url or "https://" + args.link
    make(args)
