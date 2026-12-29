#!/usr/bin/env python3
"""Make branded share cards from the first page of every published PDF.

For each PDF under assets/ (briefings, Focus On, consultation responses, food
life-cycle pieces) this writes three JPEG cards to assets/creatives/<slug>/:

  card-1200x627.jpg   LinkedIn link preview and the site's og:image
  card-1080x1080.jpg  square feed post
  card-1080x1350.jpg  portrait feed post (best on mobile)

and records them in _data/creatives.yml so pages can use the cards as buttons.

Run from the repo root:   python3 _scripts/creatives/make_cards.py [--only <slug>]
Needs: pdftoppm and pdfinfo (poppler-utils), Pillow, PyYAML.
Tool samples (tools/), puzzles and site plans are skipped on purpose.

Added 29 November 2026 (Marketing, Branding and Creatives chat).
"""
import argparse, glob, os, re, subprocess, sys, tempfile, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "assets", "creatives")
RED, INK, MUTED, BG, RULE = (166, 28, 28), (26, 26, 26), (90, 90, 90), (247, 245, 244), (210, 205, 202)
SIZES = [(1200, 627), (1080, 1080), (1080, 1350)]

# Kicker shown above the title, by folder.
KICKERS = [
    ("assets/consultations/", "Consultation response"),
    ("assets/focus-on-", "Focus On"),
    ("assets/terra-firma/2026-12-young-explorer", "Young Explorer"),
    ("assets/terra-firma/2027-01-young-explorer", "Young Explorer"),
    ("assets/terra-firma/", "Terra Firma"),
    ("assets/briefings/elements/", "Element briefing"),
    ("assets/beef/", "Life cycle"), ("assets/pork/", "Life cycle"), ("assets/poultry/", "Life cycle"),
    ("assets/sheep/", "Life cycle"), ("assets/game/", "Life cycle"), ("assets/seafood/", "Life cycle"),
    ("assets/briefings/", "Briefing"),
]

def font_path():
    for p in ["/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf",
              os.path.join(ROOT, "assets/fonts/source-sans-3.woff")]:
        if os.path.exists(p):
            return p
    sys.exit("Source Sans 3 not found")

FONT = font_path()

def font(size, weight=700):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f

def kicker_for(rel):
    for prefix, k in KICKERS:
        if rel.startswith(prefix):
            return k
    return "Briefing"

def front_matter(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}

def find_post(rel):
    """The post or page that links this PDF (first match, posts first)."""
    for path in sorted(glob.glob(os.path.join(ROOT, "_posts", "*.md"))) + \
                sorted(glob.glob(os.path.join(ROOT, "*.md"))) + \
                sorted(glob.glob(os.path.join(ROOT, "_learn", "*.md"))):
        if os.path.basename(path) in ("WEBSITE-UPDATES.md", "README.md"):
            continue
        if "/" + rel in open(path, encoding="utf-8").read():
            return os.path.relpath(path, ROOT)
    return None

def clean_title(t):
    return re.sub(r"\s*\|\s*Robert J\. Park\s*$", "", (t or "").strip())

def pdf_title(pdf):
    info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    for line in info.splitlines():
        if line.startswith("Title:"):
            return clean_title(line.split(":", 1)[1])
    return ""

def first_page(pdf, tmp):
    stem = os.path.join(tmp, "p1")
    subprocess.run(["pdftoppm", "-r", "150", "-f", "1", "-l", "1", "-png", "-singlefile", pdf, stem], check=True)
    return Image.open(stem + ".png").convert("RGB")

def paste_page(canvas, page, h, x, y):
    p = page.copy()
    p.thumbnail((10_000, h), Image.LANCZOS)
    sh = Image.new("RGBA", (p.width + 40, p.height + 40), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([20, 24, p.width + 20, p.height + 24], fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    canvas.paste(sh, (x - 20, y - 20), sh)
    canvas.paste(p, (x, y))
    ImageDraw.Draw(canvas).rectangle([x, y, x + p.width - 1, y + p.height - 1], outline=RULE)
    return p.size

def wrap(title, width, max_lines):
    lines = textwrap.wrap(title, width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(" ,:;") + "…"
    return lines

def fit_title(title, draw_w, sizes, max_lines):
    """Largest font size at which the title fits draw_w in max_lines."""
    for size in sizes:
        f = font(size)
        avg = f.getlength("abcdefghijklmnopqrstuvwxyz") / 26
        lines = wrap(title, max(10, int(draw_w / avg)), max_lines)
        if all(f.getlength(l) <= draw_w for l in lines) and not lines[-1].endswith("…"):
            return f, size, lines
    f = font(sizes[-1]); avg = f.getlength("abcdefghijklmnopqrstuvwxyz") / 26
    return f, sizes[-1], wrap(title, max(10, int(draw_w / avg)), max_lines)

def make(pdf_rel, title, kicker, slug, logo, tmp):
    page = first_page(os.path.join(ROOT, pdf_rel), tmp)
    os.makedirs(os.path.join(OUT, slug), exist_ok=True)
    out = {}
    for W, H in SIZES:
        c = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(c)
        d.rectangle([0, 0, 13, H], fill=RED)
        lg = logo.copy(); lg.thumbnail((330, 90), Image.LANCZOS)
        if W > H:  # landscape: text left, page right
            ph = H - 90
            pw = int(page.width * ph / page.height)
            px = W - pw - 60
            paste_page(c, page, ph, px, 45)
            tx, tw, ty = 60, px - 110, 70
            f, size, lines = fit_title(title, tw, [50, 46, 42, 38, 34], 5)
        else:  # square / portrait: text top, page below
            tx, tw, ty = 70, W - 140, 70
            f, size, lines = fit_title(title, tw, [56, 50, 46, 42, 38], 3 if W == H else 4)
        d.text((tx, ty), kicker.upper(), font=font(26, 700), fill=RED)
        ty += 50
        for ln in lines:
            d.text((tx, ty), ln, font=f, fill=INK)
            ty += int(size * 1.12)
        if W <= H:
            room = H - ty - 30 - (lg.height + 75)
            pw = int(page.width * room / page.height)
            paste_page(c, page, room, (W - pw) // 2, ty + 30)
        c.paste(lg, (tx, H - lg.height - 40), lg)
        d.text((tx + lg.width + 24, H - 40 - lg.height // 2 - 14), "Read it free at robertjpark.co.uk",
               font=font(24, 500), fill=MUTED)
        name = f"card-{W}x{H}.jpg"
        c.save(os.path.join(OUT, slug, name), "JPEG", quality=84, optimize=True, progressive=True)
        out[f"{W}x{H}"] = f"/assets/creatives/{slug}/{name}"
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="make cards for one slug only")
    args = ap.parse_args()
    logo = Image.open(os.path.join(ROOT, "assets/brand/logo.png")).convert("RGBA")
    pdfs = sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "assets", "**", "*.pdf"), recursive=True))
    records = []
    with tempfile.TemporaryDirectory() as tmp:
        for rel in pdfs:
            slug = os.path.splitext(os.path.basename(rel))[0].lower()
            if args.only and slug != args.only:
                continue
            post = find_post(rel)
            post_title = clean_title(front_matter(os.path.join(ROOT, post)).get("title")) if post else ""
            title = pdf_title(os.path.join(ROOT, rel)) or post_title or slug.replace("-", " ").capitalize()
            kicker = kicker_for(rel)
            cards = make(rel, title, kicker, slug, logo, tmp)
            records.append({"slug": slug, "title": title, "kicker": kicker, "pdf": "/" + rel,
                            "post": post, "cards": cards})
            print(f"{slug}: {title[:60]}")
    if not args.only:
        with open(os.path.join(ROOT, "_data", "creatives.yml"), "w", encoding="utf-8") as fh:
            fh.write("# Share cards made from the first page of each published PDF.\n"
                     "# Generated by _scripts/creatives/make_cards.py; do not edit by hand.\n")
            yaml.safe_dump(records, fh, sort_keys=False, allow_unicode=True, width=200)

if __name__ == "__main__":
    main()
