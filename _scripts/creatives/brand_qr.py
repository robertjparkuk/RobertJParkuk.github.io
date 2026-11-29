#!/usr/bin/env python3
"""Robert J. Park circular QR code: a scannable QR inside a white disc, framed by the
split circle from the brand mark (red left half, black right half, thin red divider).

  python3 _scripts/creatives/brand_qr.py https://robertjpark.co.uk/go/climatenow out.png [--size 400] [--on-dark]

--on-dark draws the ring in the reverse colours (red #e0484a and white), as the reversed logo does, for use
on the black panel. Error correction is Medium (the smallest code for the URL); decorative dots outside the QR are pale
grey and kept two modules clear of it, so phones read the code itself, not the pattern.
Every code made is checked with OpenCV's QR detector before it is saved.
Added 29 November 2026 (Marketing, Branding and Creatives chat).
"""
import argparse, hashlib, math, random, sys
import segno
from PIL import Image, ImageDraw

RED, INK, WHITE, PALE = (166, 28, 28, 255), (26, 26, 26, 255), (255, 255, 255, 255), (214, 208, 205, 255)
RED_REVERSE = (224, 72, 74, 255)   # the brand manual's reverse red, for ink grounds


def render(url, size=400, on_dark=False, ss=4, ec="m"):
    S = size * ss
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = cy = S / 2
    R = S * 0.47                     # outer radius of the red half
    t = S * 0.045                    # ring thickness
    g = S * 0.012                    # horizontal offset between the halves, as in the mark
    R2 = R * 0.93                    # the right half is a little smaller, as in the mark
    right = WHITE if on_dark else INK
    ring_red = RED_REVERSE if on_dark else RED

    # thin red divider, above and below the ring (as in the mark)
    bw = max(2, S * 0.008)
    d.rectangle([cx - bw / 2, cy - R - S * 0.025, cx + bw / 2, cy + R + S * 0.025], fill=ring_red)
    # red left half ring
    d.pieslice([cx - g - R, cy - R, cx - g + R, cy + R], 90, 270, fill=ring_red)
    # right half ring
    d.pieslice([cx + g - R2, cy - R2, cx + g + R2, cy + R2], 270, 90, fill=right)
    # hollow out both halves so each is a ring, with a dark gap before the disc
    clear = (0, 0, 0, 0)
    d.pieslice([cx - g - (R - t), cy - (R - t), cx - g + (R - t), cy + (R - t)], 90, 270, fill=clear)
    d.pieslice([cx + g - (R2 - t), cy - (R2 - t), cx + g + (R2 - t), cy + (R2 - t)], 270, 90, fill=clear)
    d.rectangle([cx - g, cy - (R2 - t), cx + g, cy + (R2 - t)], fill=clear)
    d.rectangle([cx - bw / 2, cy - R - S * 0.025, cx + bw / 2, cy - (R2 - t)], fill=ring_red)
    d.rectangle([cx - bw / 2, cy + (R2 - t), cx + bw / 2, cy + R + S * 0.025], fill=ring_red)
    # white disc
    Rw = R2 - t - S * 0.03
    d.ellipse([cx - Rw, cy - Rw, cx + Rw, cy + Rw], fill=WHITE)

    qr = segno.make(url, error=ec, micro=False)
    mat = [list(r) for r in qr.matrix]
    n = len(mat)
    side = Rw * 2 * 0.66             # QR square, well inside the disc
    m = side / n
    x0, y0 = cx - side / 2, cy - side / 2

    # decorative pale dots filling the disc, kept 2 modules clear of the code
    rnd = random.Random(hashlib.md5(url.encode()).hexdigest())
    span = int(Rw * 2 / m) + 2
    gx0 = cx - span * m / 2
    for i in range(span):
        for j in range(span):
            px, py = gx0 + (i + 0.5) * m, gx0 + (j + 0.5) * m
            if math.hypot(px - cx, py - cy) > Rw - m * 0.9:
                continue
            if x0 - 2 * m <= px <= x0 + side + 2 * m and y0 - 2 * m <= py <= y0 + side + 2 * m:
                continue
            if rnd.random() < 0.45:
                r = m * 0.38
                d.ellipse([px - r, py - r, px + r, py + r], fill=PALE)

    def finder(r, c):
        return (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)

    for r in range(n):
        for c in range(n):
            if mat[r][c] and not finder(r, c):
                px, py = x0 + (c + 0.5) * m, y0 + (r + 0.5) * m
                rr = m * 0.48
                d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=INK)
    # rounded finder "eyes": ink outer ring, red centre (the brand accent)
    for (r, c) in [(0, 0), (0, n - 7), (n - 7, 0)]:
        fx, fy = x0 + c * m, y0 + r * m
        d.rounded_rectangle([fx, fy, fx + 7 * m, fy + 7 * m], radius=m * 2.0, fill=INK)
        d.rounded_rectangle([fx + m, fy + m, fx + 6 * m, fy + 6 * m], radius=m * 1.4, fill=WHITE)
        d.rounded_rectangle([fx + 2 * m, fy + 2 * m, fx + 5 * m, fy + 5 * m], radius=m * 0.9, fill=RED)
    return img.resize((size, size), Image.LANCZOS)


def check(img, url):
    """Decode with OpenCV's WeChat QR reader (a phone-style detector) on white and on
    the dark panel, at full size and at half size. True only if every read returns the URL."""
    import numpy as np, cv2
    det = cv2.wechat_qrcode_WeChatQRCode()
    for bg in ((255, 255, 255), (26, 26, 26)):
        for scale in (1.0, 0.5):
            im = img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS)
            b = Image.new("RGB", (im.width + 60, im.height + 60), bg)
            b.paste(im, (30, 30), im)
            res, _ = det.detectAndDecode(cv2.cvtColor(np.array(b), cv2.COLOR_RGB2BGR))
            if url not in res:
                return False
    return True


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("url"); ap.add_argument("out")
    ap.add_argument("--size", type=int, default=400)
    ap.add_argument("--on-dark", action="store_true")
    a = ap.parse_args()
    im = render(a.url, a.size, a.on_dark)
    if not check(im, a.url):
        sys.exit("QR check failed: the code did not read back " + a.url)
    im.save(a.out)
    print("ok", a.out)
