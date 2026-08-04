#!/usr/bin/env python3
"""
Build a legal HTML page from an issued markdown document.

Styling is not duplicated: the <style> block is lifted verbatim from
privacy/v1.0/index.html so every page on legal.morganbeats.com stays identical.

Usage:
  python3 _build/build.py SOURCE.md OUT/index.html "TITLE" "META DESCRIPTION" "CANONICAL PATH"
"""
import re, sys, pathlib, html

REPO = pathlib.Path(__file__).resolve().parent.parent
STYLE_DONOR = REPO / "privacy" / "v1.0" / "index.html"


def donor_style():
    s = STYLE_DONOR.read_text(encoding="utf-8")
    m = re.search(r"<style>.*?</style>", s, re.S)
    if not m:
        sys.exit("could not find <style> block in the donor page")
    # One addition the privacy page never needed: indented sub-clauses (a)/(i).
    extra = """
.sub{margin:0 0 11px 0;padding-left:22px}
.cl{color:var(--slate);font-weight:600}
.dl{font-size:13.5px;margin:0 0 26px}
.formal{font-size:13px;letter-spacing:.03em;text-transform:uppercase;color:var(--slate);font-weight:500;margin:0 0 10px}
"""
    return m.group(0).replace("</style>", extra + "</style>")


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t


def convert(md):
    lines = md.split("\n")
    out, i, title, lede_done = [], 0, None, False
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()

        if not s:
            i += 1
            continue

        if s.startswith("# "):
            title = s[2:].strip()
            i += 1
            continue

        if s.startswith("## "):
            head = s[3:].strip()
            m = re.match(r"^(\d+)\.\s+(.*)$", head)
            if m:
                out.append(f'<h2><span class="num">{m.group(1)}.</span> {inline(m.group(2)).upper()}</h2>')
            else:
                out.append(f"<h2>{inline(head).upper()}</h2>")
            i += 1
            continue

        if s == "---":
            out.append("<hr />")
            i += 1
            continue

        # table
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            if len(rows) >= 2 and set("".join(rows[1]).replace(" ", "")) <= set("-:"):
                head, body = rows[0], rows[2:]
            else:
                head, body = None, rows
            t = ["<table>"]
            if head:
                t.append("<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>")
            t.append("<tbody>")
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            continue

        # indented sub-clause: (a) / (i) / (vii)
        if raw.startswith("   ") and re.match(r"^\((?:[a-z]+|[ivx]+)\)", s):
            out.append(f'<p class="sub">{inline(s)}</p>')
            i += 1
            continue

        # numbered clause "1.1 **Heading.** body"
        m = re.match(r"^(\d+\.\d+)\s+(.*)$", s)
        if m:
            out.append(f'<p><span class="cl">{m.group(1)}</span> {inline(m.group(2))}</p>')
            i += 1
            continue

        cls = ' class="sub"' if raw.startswith("   ") else ""
        out.append(f"<p{cls}>{inline(s)}</p>")
        i += 1

    # An <hr/> immediately before an <h2> doubles the rule the h2 already draws.
    cleaned = []
    for n, el in enumerate(out):
        if el == "<hr />" and n + 1 < len(out) and out[n + 1].startswith("<h2"):
            continue
        cleaned.append(el)
    return title, "\n".join(cleaned)


def main():
    src, out_path, page_title, desc, canon = sys.argv[1:6]
    pdf = sys.argv[6] if len(sys.argv) > 6 else None
    h1 = sys.argv[7] if len(sys.argv) > 7 else None
    md = pathlib.Path(src).read_text(encoding="utf-8")
    title, body = convert(md)
    sub_line = (f'<p class="formal">{html.escape(title)}</p>\n' if h1 and title and h1 != title else "")
    pdf_line = (f'<p class="dl"><a href="{pdf}">Download this document as a branded PDF</a></p>\n' if pdf else "")
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(page_title)} | Morgan Productions, LLC</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="https://legal.morganbeats.com{canon}">
<link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,500;0,700;1,400&display=swap" rel="stylesheet">
{donor_style()}</head><body><div class="sheet">
<p class="eyebrow">Morgan Productions, LLC</p><h1>{html.escape(h1 or title or page_title)}</h1><div class="rule"></div>
{sub_line}{pdf_line}{body}
<p class="foot">Morgan Productions, LLC &middot; 430 E 8th St PMB #299, Holland, MI 49423 &middot; contact@morganbeats.com</p>
</div></body></html>
"""
    p = pathlib.Path(out_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(page, encoding="utf-8")
    print(f"wrote {out_path}  ({len(page):,} bytes)")


if __name__ == "__main__":
    main()
