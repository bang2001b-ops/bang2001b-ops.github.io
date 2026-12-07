"""Build the static pages from src/*.md. Run: python build.py"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
PAGES = {"index": "Retired: Build A Cozy Life",
         "privacy": "Privacy Policy - Retired: Build A Cozy Life",
         "terms": "Terms of Service - Retired: Build A Cozy Life"}

STYLE = """body{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;max-width:760px;margin:0 auto;padding:24px 18px 60px;line-height:1.6;color:#2b2b2b;background:#fbf8f2}
h1{font-size:1.6em;margin-top:1.6em;color:#5a3e22}h2{font-size:1.15em;margin-top:1.4em;color:#5a3e22}
a{color:#2f6f4f}nav{font-size:.95em;border-bottom:1px solid #e3dccf;padding-bottom:10px}nav a{margin-right:16px}"""


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"&lt;([^@\s]+@[^&\s]+)&gt;", r'<a href="mailto:\1">\1</a>', text)
    return text


def convert(md):
    out, in_list = [], False
    for line in md.splitlines():
        if line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("# "):
            out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.strip():
            out.append(f"<p>{inline(line)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


for name, title in PAGES.items():
    body = convert((ROOT / "src" / f"{name}.md").read_text(encoding="utf-8"))
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><style>{STYLE}</style></head>
<body><nav><a href="index.html">Home</a><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Service</a></nav>
{body}
</body></html>
"""
    (ROOT / f"{name}.html").write_text(page, encoding="utf-8")
    print("wrote", name + ".html")
