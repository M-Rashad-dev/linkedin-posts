# usage: python3 tools/gen_site.py            (run from anywhere; builds pages, images and queue.json in the repo root)
# re-renders og.png when posts/N.json is newer than the image or with --force
import re, json, sys, os, glob, html, shutil, subprocess
TOOLS = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(TOOLS)
cfg = json.load(open(f"{TOOLS}/config.json"))
BASE = cfg["base_url"].rstrip('/'); FORCE = "--force" in sys.argv
PROFILE = cfg.get("linkedin", "https://www.linkedin.com/")

CSS = """*{box-sizing:border-box;margin:0}body{background:#F8F6FF;background-image:radial-gradient(rgba(139,108,246,.18) 1.6px,transparent 2px);background-size:30px 30px;
font-family:'Readex Pro',sans-serif;color:#2E2847;direction:rtl;padding:40px 16px}
.wrap{max-width:760px;margin:0 auto}.win{background:#fff;border:1.5px solid rgba(46,40,71,.1);border-radius:14px;box-shadow:0 24px 50px -30px rgba(139,108,246,.6);overflow:hidden;margin-bottom:26px}
.bar{height:44px;background:#F1EDFF;border-bottom:1.5px solid rgba(46,40,71,.08);display:flex;align-items:center;gap:8px;padding:0 16px;direction:ltr}
.bar i{width:12px;height:12px;border-radius:50%;display:inline-block}.bar span{margin-left:14px;font:500 14px 'JetBrains Mono',monospace;color:#7A7398}
.win img{display:block;width:100%}.txt{padding:26px 28px;font-size:18px;line-height:1.9;overflow-wrap:anywhere}.txt div{unicode-bidi:plaintext;text-align:start}
.btn{display:inline-block;background:#8B6CF6;color:#fff;text-decoration:none;padding:12px 22px;border-radius:8px;font-weight:600}
.head{display:flex;justify-content:space-between;align-items:center;margin-bottom:22px}.wm{font:600 18px 'JetBrains Mono',monospace;direction:ltr}.wm b{color:#8B6CF6}
.list a{display:block;color:#2E2847;text-decoration:none;padding:16px 20px;border-bottom:1px solid #F1EDFF;font-weight:600}.list a span{color:#8B6CF6;margin-left:10px;font-family:'JetBrains Mono',monospace}"""
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@400;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">'
WM = '<div class="wm">M<b>.</b>Rashad<b>.</b>Dev</div>'
BAR = lambda f: f'<div class="bar"><i style="background:#FF7EB0"></i><i style="background:#FFD43B"></i><i style="background:#8B6CF6"></i><span>{html.escape(f)}</span></div>'

posts = sorted((json.load(open(p)) for p in glob.glob(f"{SITE}/posts/*.json")), key=lambda p: p["n"])
os.makedirs(f"{SITE}/p", exist_ok=True)
for p in posts:
    d = f"{SITE}/p/{p['slug']}"; os.makedirs(d, exist_ok=True)
    pj, png = f"{SITE}/posts/{p['n']}.json", f"{d}/og.png"
    if FORCE or not os.path.exists(png) or os.path.getmtime(pj) > os.path.getmtime(png):
        subprocess.run(["python3", f"{TOOLS}/shot.py", pj, png], check=True); print("rendered", p["n"])
    url = f"{BASE}/p/{p['slug']}/"; img = f"{url}og.png"
    t, ds = html.escape(p["og_title"]), html.escape(p["og_desc"])
    open(f"{d}/index.html", "w").write(f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t} | M.Rashad.Dev</title><meta name="description" content="{ds}">
<meta property="og:type" content="article"><meta property="og:title" content="{t}"><meta property="og:description" content="{ds}">
<meta property="og:image" content="{img}"><meta property="og:image:width" content="2400"><meta property="og:image:height" content="1254">
<meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">
{FONTS}<style>{CSS}</style></head><body><div class="wrap"><div class="head">{WM}<a class="btn" href="{PROFILE}">تابعني على LinkedIn</a></div>
<div class="win">{BAR(p['file'])}<img src="og.png" alt="{t}"><div class="txt">{''.join(f'<div dir="{"ltr" if re.fullmatch(r"[^\u0600-\u06FF]+",l.strip() or "x") else "rtl"}">{html.escape(l) if l.strip() else "&nbsp;"}</div>' for l in p['text'].split(chr(10)))}</div></div>
<a class="btn" href="{BASE}/">كل البوستات</a></div></body></html>""")
items = "".join(f'<a href="p/{p["slug"]}/"><span>#{p["n"]}</span>{html.escape(p["og_title"])}</a>' for p in reversed(posts))
open(f"{SITE}/index.html", "w").write(f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>M.Rashad.Dev — Posts</title>{FONTS}<style>{CSS}</style></head><body><div class="wrap"><div class="head">{WM}<a class="btn" href="{PROFILE}">LinkedIn</a></div>
<div class="win">{BAR('posts.md')}<div class="list">{items}</div></div></div></body></html>""")
open(f"{SITE}/.nojekyll", "w").write("")
# ---- queue.json for the Zapier workflow (keys: date -> slot am/pm) ----
RES = re.compile(r"[\\|{}@\[\]()<>#*_~]")
def little(t):
    """LinkedIn little-text: escape reserved chars once; keep #Tags as real hashtags."""
    tags = {}
    def keep(m):
        k = f"\x00{len(tags)}\x00"; tags[k] = "{hashtag|\\#|" + m.group(1) + "}"; return k
    t = re.sub(r"(?<![\w&])#([A-Za-z][A-Za-z0-9_]*)", keep, t)
    t = RES.sub(lambda m: "\\" + m.group(0), t)
    for k, v in tags.items(): t = t.replace(k, v)
    return t
queue = {}
for p in posts:
    if not p.get("date"): continue
    url = f"{BASE}/p/{p['slug']}/"
    comment = little(p["text"]) if cfg.get("escape_little_text", True) else p["text"]
    queue.setdefault(p["date"], {})[p["slot"]] = {"n": p["n"], "comment": comment, "url": url, "image": url + "og.png",
        "title": p["og_title"], "description": p["og_desc"]}
json.dump(queue, open(f"{SITE}/queue.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(posts), "posts,", sum(len(v) for v in queue.values()), "queued")
