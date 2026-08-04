#!/usr/bin/env python3
# The Approval Line — static site generator.
# Mirrors the dangguel-site conventions: every page is one self-contained HTML
# file with inlined CSS, output into index/, no build step on Cloudflare.

import os, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index")
SITE = "The Approval Line"
BASE = "https://approval-line.yunhouak.workers.dev"
GA = "G-XXXXXXXXXX"  # replace with the new GA4 property

CSS = """
:root{
  --paper:#E9EAE6; --paper-2:#F3F4F1; --ink:#1B2430; --ink-soft:#3A4655;
  --muted:#6E7580; --rule:#C9CBC4; --seal:#D2352A; --seal-ink:#A82A21;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:"Source Serif 4",Georgia,"Noto Serif KR",serif;
  font-size:19px;line-height:1.68;font-optical-sizing:auto}
h1,h2,h3,.display{font-family:"Bricolage Grotesque","Archivo",system-ui,sans-serif;
  font-weight:700;letter-spacing:-.02em;line-height:1.08;margin:0}
.mono{font-family:"IBM Plex Mono",ui-monospace,monospace;
  font-size:.72rem;letter-spacing:.14em;text-transform:uppercase}
a{color:inherit}
.wrap{max-width:760px;margin:0 auto;padding:0 24px}
.wide{max-width:1040px;margin:0 auto;padding:0 24px}

/* ---- masthead ---- */
header.top{border-bottom:1px solid var(--rule);position:sticky;top:0;z-index:40;
  background:var(--paper);backdrop-filter:saturate(1.2)}
.top-in{display:flex;align-items:center;justify-content:space-between;
  height:62px;max-width:1040px;margin:0 auto;padding:0 24px}
.brand{display:flex;align-items:baseline;gap:10px;text-decoration:none}
.brand b{font-family:"Bricolage Grotesque",sans-serif;font-size:1.05rem;letter-spacing:-.01em}
.brand span{color:var(--seal)}
nav.desk{display:flex;gap:26px}
nav.desk a{text-decoration:none;color:var(--ink-soft);font-family:"IBM Plex Mono",monospace;
  font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;padding:4px 0;
  border-bottom:1px solid transparent}
nav.desk a:hover,nav.desk a:focus-visible{border-bottom-color:var(--seal)}
#menuBtn{display:none;background:none;border:1px solid var(--rule);border-radius:2px;
  width:38px;height:32px;cursor:pointer;align-items:center;justify-content:center}
#menuBtn span{display:block;width:16px;height:1.5px;background:var(--ink);position:relative}
#menuBtn span::before,#menuBtn span::after{content:"";position:absolute;left:0;width:16px;
  height:1.5px;background:var(--ink)}
#menuBtn span::before{top:-5px}#menuBtn span::after{top:5px}
#mobileMenu{display:none;border-top:1px solid var(--rule);background:var(--paper-2)}
#mobileMenu.open{display:block}
#mobileMenu a{display:block;padding:14px 24px;text-decoration:none;color:var(--ink);
  border-bottom:1px solid var(--rule);font-family:"IBM Plex Mono",monospace;
  font-size:.72rem;letter-spacing:.12em;text-transform:uppercase}
@media(max-width:760px){nav.desk{display:none}#menuBtn{display:flex}}

/* ---- signature: the approval strip ---- */
.stamp-row{display:flex;border:1px solid var(--ink);width:max-content;max-width:100%;
  background:var(--paper-2)}
.stamp{border-right:1px solid var(--ink);min-width:74px;text-align:center}
.stamp:last-child{border-right:none}
.stamp .lbl{font-family:"IBM Plex Mono",monospace;font-size:.55rem;letter-spacing:.1em;
  padding:3px 6px;border-bottom:1px solid var(--ink);text-transform:uppercase;color:var(--ink-soft)}
.stamp .box{height:46px;display:flex;align-items:center;justify-content:center}
.stamp .seal{width:30px;height:30px;border:1.5px solid var(--seal);border-radius:50%;
  color:var(--seal);font-family:"Bricolage Grotesque",sans-serif;font-size:.62rem;
  display:flex;align-items:center;justify-content:center;transform:rotate(-9deg);opacity:.9}
.stamp.pending .box::after{content:"";width:30px;height:30px;border:1.5px dashed var(--rule);
  border-radius:50%}

/* ---- hero ---- */
.hero{padding:78px 0 54px;border-bottom:1px solid var(--rule)}
.hero .eyebrow{color:var(--seal);margin-bottom:22px}
.hero h1{font-size:clamp(2.4rem,6.2vw,4.05rem);max-width:15ch}
.hero p.lede{font-size:1.16rem;color:var(--ink-soft);max-width:56ch;margin:26px 0 34px}
.hero .strip{margin-top:8px}

/* ---- generic sections ---- */
section{padding:56px 0;border-bottom:1px solid var(--rule)}
section h2{font-size:clamp(1.5rem,3.4vw,2.1rem);margin-bottom:8px}
section .kicker{color:var(--seal);margin-bottom:18px}
.grid{display:grid;gap:1px;background:var(--rule);border:1px solid var(--rule);margin-top:28px}
@media(min-width:720px){.grid.two{grid-template-columns:1fr 1fr}}
.cell{background:var(--paper);padding:26px}
.cell h3{font-size:1.12rem;margin-bottom:8px}
.cell p{margin:0;color:var(--ink-soft);font-size:.96rem}
.cell a{text-decoration:none}
.cell a:hover h3{color:var(--seal)}

/* ---- article ---- */
article{padding:56px 0 24px}
article h1{font-size:clamp(2rem,5vw,3rem);max-width:20ch}
article .meta{color:var(--muted);margin:22px 0 30px;display:flex;gap:14px;flex-wrap:wrap}
article h2{font-size:1.45rem;margin:44px 0 12px}
article h3{font-size:1.1rem;margin:30px 0 8px}
article p{margin:0 0 20px}
article ul,article ol{margin:0 0 20px;padding-left:22px}
article li{margin-bottom:9px}
article strong{font-weight:600}
blockquote{margin:30px 0;padding:18px 24px;border-left:2px solid var(--seal);
  background:var(--paper-2);font-size:1.02rem;color:var(--ink-soft)}
.note{border:1px dashed var(--seal);padding:16px 20px;margin:28px 0;background:var(--paper-2)}
.note .mono{color:var(--seal);display:block;margin-bottom:6px}
.note p{margin:0;font-size:.95rem;color:var(--ink-soft)}
table{width:100%;border-collapse:collapse;margin:26px 0;font-size:.94rem}
th,td{border:1px solid var(--rule);padding:10px 12px;text-align:left;vertical-align:top}
th{background:var(--paper-2);font-family:"IBM Plex Mono",monospace;font-size:.66rem;
  letter-spacing:.1em;text-transform:uppercase;font-weight:500}

/* ---- cta ---- */
.cta{background:var(--ink);color:var(--paper);padding:44px 0;border:none}
.cta h2{color:var(--paper)}
.cta p{color:#B9C0C9;max-width:52ch}
.btn{display:inline-block;margin-top:18px;background:var(--seal);color:#fff;
  text-decoration:none;padding:13px 26px;font-family:"IBM Plex Mono",monospace;
  font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;border-radius:2px}
.btn:hover{background:var(--seal-ink)}

/* ---- tool ---- */
.tool{border:1px solid var(--ink);background:var(--paper-2);margin:34px 0}
.tool .bar{border-bottom:1px solid var(--ink);padding:10px 18px;display:flex;
  justify-content:space-between;align-items:center}
.tool .body{padding:22px 18px}
.tool input{width:100%;padding:13px 14px;border:1px solid var(--ink);background:var(--paper);
  font-family:"IBM Plex Mono",monospace;font-size:.9rem;border-radius:2px}
.tool input:focus{outline:2px solid var(--seal);outline-offset:1px}
.res{margin-top:18px;display:grid;gap:1px;background:var(--rule);border:1px solid var(--rule)}
.res .row{background:var(--paper);padding:14px 16px;display:grid;gap:4px}
.res .row .kr{font-family:"Bricolage Grotesque",sans-serif;font-size:1.15rem}
.res .row .en{color:var(--ink-soft);font-size:.94rem}
.res .row .hint{color:var(--muted);font-size:.85rem}
.empty{color:var(--muted);font-size:.94rem;margin:14px 0 0}

footer{padding:40px 0 56px;color:var(--muted);font-size:.86rem}
footer a{color:var(--ink-soft)}
:focus-visible{outline:2px solid var(--seal);outline-offset:2px}
@media(prefers-reduced-motion:no-preference){
  .reveal{opacity:0;transform:translateY(14px);transition:opacity .6s ease,transform .6s ease}
  .reveal.in{opacity:1;transform:none}
}
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
 '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
 '<link href="https://fonts.googleapis.com/css2?'
 'family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&'
 'family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&'
 'family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">')

NAV = [("/", "Home"), ("/titles", "Titles"), ("/what-its-like", "Reality check"),
       ("/interview-questions", "Interviews"), ("/korean-company-usa", "US offices"),
       ("/relative-grading", "Evaluation"), ("/severance-pay", "Severance")]

def stamp_row(labels, signed=1):
    cells = ""
    for i, l in enumerate(labels):
        if i < signed:
            box = '<div class="box"><div class="seal">OK</div></div>'
            cls = "stamp"
        else:
            box = '<div class="box"></div>'
            cls = "stamp pending"
        cells += f'<div class="{cls}"><div class="lbl">{l}</div>{box}</div>'
    return f'<div class="stamp-row">{cells}</div>'

AUTHOR = {
  "@type": "Person",
  "name": "Yunho",
  "jobTitle": "HR/HRD manager",
  "description": "HR and HRD practitioner at a foreign-invested chemical materials "
                 "company in Korea since 2010; runs an HR consultancy.",
  "knowsAbout": ["Korean labor law", "Korean corporate culture", "recruitment",
                 "performance evaluation", "employee onboarding"],
}

def build_jsonld(title, desc, path):
    import json
    graph = [
      {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/",
       "name": SITE, "inLanguage": "en",
       "publisher": {"@id": BASE + "/#author"}},
      dict(AUTHOR, **{"@id": BASE + "/#author", "url": BASE + "/about"}),
    ]
    if path != "/":
        graph.append({
          "@type": "Article", "@id": BASE + path + "#article",
          "headline": title, "description": desc,
          "mainEntityOfPage": BASE + path, "inLanguage": "en",
          "author": {"@id": BASE + "/#author"},
          "publisher": {"@id": BASE + "/#author"},
          "isPartOf": {"@id": BASE + "/#website"},
        })
        graph.append({
          "@type": "BreadcrumbList", "@id": BASE + path + "#crumbs",
          "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": title, "item": BASE + path},
          ]})
    data = {"@context": "https://schema.org", "@graph": graph}
    return ('<script type="application/ld+json">'
            + json.dumps(data, ensure_ascii=False) + '</script>')

def shell(title, desc, path, body, jsonld=""):
    jsonld = jsonld or build_jsonld(title, desc, path)
    nav_d = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="MWkxE4aIcQDmYXY2gFpXUxmSrP0eFj0-97NtnKrtzUM">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="author" content="Yunho">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
{FONTS}
<style>{CSS}</style>
{jsonld}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('js',new Date());gtag('config','{GA}');</script>
</head><body>
<header class="top">
  <div class="top-in">
    <a class="brand" href="/"><b>The Approval<span>&nbsp;Line</span></b></a>
    <nav class="desk">{nav_d}</nav>
    <button id="menuBtn" onclick="toggleMenu()" aria-label="Menu" aria-expanded="false"><span></span></button>
  </div>
  <div id="mobileMenu">{nav_d}</div>
</header>
{body}
<footer><div class="wrap">
  <p>{SITE} — written by a working HR manager at a foreign-invested manufacturer in Korea.
  Nothing here is legal advice.</p>
  <p><a href="/">Home</a> · <a href="/titles">Title decoder</a> · <a href="/about">About</a></p>
</div></footer>
<script>
function toggleMenu(){{var m=document.getElementById('mobileMenu'),b=document.getElementById('menuBtn');
 var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o);}}
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{
 if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{threshold:.12}});
document.querySelectorAll('.reveal').forEach(function(e){{io.observe(e);}});
</script>
</body></html>"""

def write(name, content):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name, len(content), "bytes")
