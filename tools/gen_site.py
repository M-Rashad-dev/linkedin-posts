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
# ---- index.html: schedule list with status + filter ----
from datetime import datetime
from zoneinfo import ZoneInfo
CAIRO = ZoneInfo("Africa/Cairo")
DAYS = ["الاتنين", "التلات", "الأربع", "الخميس", "الجمعة", "السبت", "الحد"]
MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
SLOT_TIME = {"am": (8, "8:00 الصبح"), "pm": (18, "6:00 بالليل")}
rows = []
for p in sorted(posts, key=lambda p: p["n"]):
    if p.get("posted_at"):
        dt = datetime.fromisoformat(p["posted_at"]).astimezone(CAIRO)
        hh = dt.hour % 12 or 12
        when = f'{DAYS[dt.weekday()]} {dt.day} {MONTHS[dt.month-1]} · {hh}:{dt.minute:02d} {"الصبح" if dt.hour < 12 else ("العصر" if dt.hour < 18 else "بالليل")}'
        ts = int(dt.timestamp() * 1000)
    elif p.get("date") and p.get("slot") in SLOT_TIME:
        h, label = SLOT_TIME[p["slot"]]
        dt = datetime.fromisoformat(p["date"]).replace(hour=h, tzinfo=CAIRO)
        when = f'{DAYS[dt.weekday()]} {dt.day} {MONTHS[dt.month-1]} · {label}'
        ts = int(dt.timestamp() * 1000)
    else:
        when, ts = "مش متحدد له معاد", 0
    rows.append(f'<a class="row" data-ts="{ts}" href="p/{p["slug"]}/"><bdi class="num">#{p["n"]}</bdi>'
                f'<div class="info"><div class="ttl" dir="rtl">{html.escape(p["og_title"])}</div><div class="when">{when}</div></div>'
                f'<span class="st"></span></a>')
LIST_CSS = """.filters{display:flex;gap:8px;padding:14px 20px;border-bottom:1px solid #F1EDFF;flex-wrap:wrap}
.filters button{font:600 14px 'Readex Pro',sans-serif;border:1.5px solid #E4DDFF;background:#fff;color:#5B5477;padding:7px 16px;border-radius:999px;cursor:pointer}
.filters button.on{background:#8B6CF6;border-color:#8B6CF6;color:#fff}.filters button b{font-family:'JetBrains Mono',monospace;font-weight:500;margin-inline-start:6px;opacity:.8}
.list .row{display:flex;align-items:center;gap:14px;color:#2E2847;text-decoration:none;padding:14px 20px;border-bottom:1px solid #F1EDFF}
.row:hover{background:#FBFAFF}.row .num{flex:0 0 44px;color:#8B6CF6;font:600 15px 'JetBrains Mono',monospace;direction:ltr;text-align:center}
.info{flex:1;min-width:0}.ttl{font-weight:600;line-height:1.6;text-align:right;unicode-bidi:isolate}.when{font-size:13.5px;color:#7A7398;margin-top:3px}
.st{flex:0 0 auto;font-size:13px;font-weight:600;padding:5px 12px;border-radius:999px;white-space:nowrap}
.st.done{background:#E3F7EC;color:#1E7A4A}.st.next{background:#8B6CF6;color:#fff}.st.wait{background:#F1EDFF;color:#6B5FA8}
.note{font-size:13px;color:#7A7398;padding:14px 20px}.empty{padding:22px 20px;color:#7A7398;display:none}"""
JS = """<script>
(function(){var now=Date.now(),rows=[].slice.call(document.querySelectorAll('.row')),next=null,c={all:rows.length,done:0,wait:0};
rows.forEach(function(r){var t=+r.dataset.ts,st=r.querySelector('.st');
 if(t&&t<=now){r.dataset.s='done';st.className='st done';st.textContent='✓ نزل';c.done++;}
 else{r.dataset.s='wait';st.className='st wait';st.textContent='لسه';c.wait++;if(t&&(!next||t<+next.dataset.ts))next=r;}});
if(next){var s=next.querySelector('.st');s.className='st next';s.textContent='الجاي';}
var bs=[].slice.call(document.querySelectorAll('.filters button'));
bs.forEach(function(b){b.querySelector('b').textContent=c[b.dataset.f];
 b.onclick=function(){bs.forEach(function(x){x.classList.toggle('on',x===b)});var f=b.dataset.f,n=0;
  rows.forEach(function(r){var v=f==='all'||r.dataset.s===f;r.style.display=v?'':'none';if(v)n++;});
  document.querySelector('.empty').style.display=n?'none':'block';};});})();
</script>"""
items = "".join(rows)
open(f"{SITE}/index.html", "w").write(f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>M.Rashad.Dev — Posts</title>{FONTS}<style>{CSS}{LIST_CSS}</style></head><body><div class="wrap"><div class="head">{WM}<a class="btn" href="{PROFILE}">LinkedIn</a></div>
<div class="win">{BAR('posts.md')}<div class="filters"><button class="on" data-f="all">الكل<b></b></button><button data-f="done">نزل<b></b></button><button data-f="wait">لسه منزلش<b></b></button></div>
<div class="list">{items}</div><div class="empty">مفيش بوستات هنا.</div>
<div class="note">المواعيد بتوقيت القاهرة. علامة "نزل" معناها إن معاد البوست عدّى.</div></div></div>{JS}</body></html>""")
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
    if not p.get("date") or p.get("posted_at"): continue  # posted_at = already published by hand/test
    url = f"{BASE}/p/{p['slug']}/"
    comment = little(p["text"]) if cfg.get("escape_little_text", True) else p["text"]
    queue.setdefault(p["date"], {})[p["slot"]] = {"n": p["n"], "comment": comment, "url": url, "image": url + "og.png",
        "title": p["og_title"], "description": p["og_desc"]}
json.dump(queue, open(f"{SITE}/queue.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(posts), "posts,", sum(len(v) for v in queue.values()), "queued")
