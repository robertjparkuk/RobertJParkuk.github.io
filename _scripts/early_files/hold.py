#!/usr/bin/env python3
"""Keep the files of unpublished pieces off the live site until their dates.

Jekyll hides a future-dated post, but copies its PDFs to the site straight away.
The deploy workflow runs this before the build, in its own throwaway checkout. It
takes the early files out of that copy only; the repo keeps them, and the first
build after the date publishes them together with the post.

Two rules:
1. Automatic. A PDF linked from a post dated in the future is held, unless something
   already public links to it or to its screen or print twin. If in doubt the PDF is left alone.
2. Listed. _data/early_holds.json names anything else to hold, with its date (UTC).
   "files" are held. "unlink" pages stay up, but lose their links to those files.

See what would be held (changes nothing):  python3 _scripts/early_files/hold.py
Try another moment:                        ... --now 2027-01-04T08:00
"""
import argparse, datetime as dt, glob, json, os, re, sys
import yaml

UTC = dt.timezone.utc
# A post that falls due while the build is running must not go live without its PDF.
GRACE = dt.timedelta(minutes=15)
PDF = re.compile(r"/(assets/[^\s\"'()<>|{}]+?\.pdf)")
# These name files without showing them to a reader, or check the date themselves.
NOT_PUBLIC = ("_data/creatives.yml", "_data/terra_firma.yml", "_data/early_holds.json",
              "WEBSITE-UPDATES.md", "_scripts/", "_site", ".git/", "vendor/", "node_modules/")


def when(value):
    if not isinstance(value, dt.datetime):
        text = re.sub(r"\s+([+-]\d{2}):?(\d{2})$", r"\1:\2", str(value).strip()).replace("Z", "+00:00")
        value = dt.datetime.fromisoformat(text)
    return value.replace(tzinfo=UTC) if value.tzinfo is None else value.astimezone(UTC)


def read(path):
    with open(path, encoding="utf-8", errors="ignore") as fh:
        return fh.read()


def plan(now):
    """Return ({file: date}, {page to unlink: set of files})."""
    due = now + GRACE
    held, unlink = {}, {}
    for h in json.load(open("_data/early_holds.json", encoding="utf-8")):
        if when(h["until"]) <= due:
            continue
        for f in h["files"]:
            held[f] = when(h["until"])
        for page in h.get("unlink", []):
            unlink.setdefault(page, set()).update(h["files"])

    future = {}
    for path in glob.glob("_posts/*"):
        m = re.search(r"^date:\s*[\"']?([^\"'\n#]+)", read(path).split("\n---", 1)[0], re.M)
        date = when(m.group(1) if m else os.path.basename(path)[:10])
        if date > due:
            future[path] = date

    # Tools whose card is not listed yet do not count as public.
    unlisted = {c["page"].lstrip("/") for g in yaml.safe_load(read("_data/tools.yml")) for c in g["items"]
                if c.get("from") and int(c["from"]) > int(due.strftime("%Y%m%d%H%M"))}
    public = set()
    for path in glob.glob("**/*", recursive=True):
        if (path in future or path in held or path in unlisted or path in unlink or path.startswith(NOT_PUBLIC)
                or not path.endswith((".html", ".md", ".yml", ".json", ".js", ".csv", ".xml"))):
            continue
        public.update(PDF.findall(read(path)))
    for path, date in future.items():
        for pdf in PDF.findall(read(path)):
            twin = pdf.replace("-print.pdf", ".pdf") if pdf.endswith("-print.pdf") else pdf[:-4] + "-print.pdf"
            if not {pdf, twin} & public and os.path.exists(pdf):
                held[pdf] = min(date, held.get(pdf, date))
    return held, unlink


def without_links(text, files):
    for f in files:
        url = re.escape("/" + f)
        text = re.sub(r'<a\b[^>]*href="%s"[^>]*>(.*?)</a>' % url, r"\1", text, flags=re.S)
        pair = r'\["[^"]*", "%s"\]' % url          # ["Title", "/file.pdf"] in a tool's data
        text = re.sub(pair + r", |, " + pair + "|" + pair, "", text)
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="remove the files from this checkout (deploy workflow only)")
    ap.add_argument("--now", type=when, default=dt.datetime.now(UTC))
    a = ap.parse_args()
    if a.apply and os.environ.get("GITHUB_ACTIONS") != "true":
        sys.exit("--apply deletes files from the checkout, so it only runs in the deploy workflow.")
    held, unlink = plan(a.now)
    for f, date in sorted(held.items(), key=lambda x: (x[1], x[0])):
        print(f"{date:%Y-%m-%d %H:%M} UTC  {f}")
    for page, files in unlink.items():
        print("links taken out of", page)
    print(len(held), "files held")
    if a.apply:
        for page, files in unlink.items():
            text = without_links(read(page), files)
            with open(page, "w", encoding="utf-8") as fh:
                fh.write(text)
        cards = yaml.safe_load(read("_data/creatives.yml"))      # lists the PDFs in the Site Index and search
        with open("_data/creatives.yml", "w", encoding="utf-8") as fh:
            yaml.safe_dump([c for c in cards if c["pdf"].lstrip("/") not in held], fh, sort_keys=False, allow_unicode=True)
        for f in held:
            if os.path.exists(f):
                os.remove(f)


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    main()
