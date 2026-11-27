#!/usr/bin/env python3
"""Builds the TopFlight Services redesign mockups for Vinny:
topflight1/, topflight2/, topflight3/ (homepage directions).  Vinny's own logo is used as-is.
Mockups only: hidden from search engines, not linked from the HBLiving menu.
Product names, SKUs and images come from the live catalog at topflight-services.com (J&M Technologies)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = "https://images.jmcatalog.com/prdimgs/Top4fl2ight2/"
# Vinny's own logo, unchanged, served from his live site.
LOGO = "https://www.topflight-services.com/custom/Themes/Theme3/images/header-logo.png"

PRODUCTS = [
    ("CATALINA", "2-Ply Toilet Tissue, 4.33 x 3.50 in, White", "CATAL-TPV-4335C-CS", "CATAL/CATALTPV-4335.JPG"),
    ("CATALINA", "1-Ply Roll Towel, 7.7 in x 600 ft, White", "CATAL-RT-TR14610-CS", "CATAL/CATALRT-TRI14610.JPG"),
    ("DIAL", "Gold Antibacterial Liquid Hand Soap + Aloe, Gallon", "DIAL-88047-CS", "DIAL/DIAL88047.JPG"),
    ("DIAMOND GLOVES", "Advance IF-40 Nitrile Powder-Free, Medium", "DIAMGL-BPF-40M-CS", "DIAMGL/DIAMGLBPF-40.JPG"),
    ("TOPFLIGHT", "Low Density Liner, 40 x 46, 1.3 mil, Black", "TOPFL-B48M-CS", "TOPFL/TOPFLBLACKLINER.JPG"),
]

CATS = [
    ("Janitorial Supplies", "Chemicals, liners, matting, equipment, paper and restroom.", "TOPFL/TOPFLCLEARLINER.JPG"),
    ("Skin &amp; Personal Care", "Soaps, sanitizers, dispensers and hygiene products.", "GOJ/GOJ3659-12.JPG"),
    ("Food Service", "Cups, lids, containers, cutlery, napkins and plates.", "CATAL/CATALTD-HC12W.JPG"),
    ("PPE", "Gloves, masks, footwear, hearing protection and grounds tools.", "DIAMGL/DIAMGLN52.JPG"),
    ("Packaging", "Bubble, corrugated, kraft, strapping and shipping supplies.", None),
    ("Janitorial Services", "Ongoing janitorial service from the TopFlight crew.", None),
]

BRANDS = ["RUBBERMAID", "GOJO", "PURELL", "DIAL", "LYSOL", "ETTORE", "CATALINA", "DIAMOND"]

THEMES = {
    1: dict(name="Navy and Gold", hero="split", dark="#0E1F3A", deep="#08142A", line="#23365A",
            acc="#C9A227", acc_text="#0E1F3A", acc_light="#F2D36B", band="#F4F1E6", band_line="#E5DFC8",
            eyebrow="#8A6D12", mark_wing="#C9A227", mark_tf="#FFFFFF", head_bg="#0E1F3A", head_fg="#FFFFFF",
            font_h="Oswald", font_link="Oswald:wght@500;600;700"),
    2: dict(name="Black and Flight Blue", hero="split", dark="#111214", deep="#000000", line="#2A2C31",
            acc="#1F6FD1", acc_text="#FFFFFF", acc_light="#8DBDF7", band="#EEF4FD", band_line="#D6E5FA",
            eyebrow="#1A5DB0", mark_wing="#FFFFFF", mark_tf="#8DBDF7", head_bg="#000000", head_fg="#FFFFFF",
            font_h="Barlow Condensed", font_link="Barlow+Condensed:wght@500;600;700"),
    3: dict(name="Light and Safety Orange", hero="photo", dark="#13233F", deep="#0C172B", line="#24365A",
            acc="#E8731A", acc_text="#13233F", acc_light="#FFB36B", band="#FFF3E8", band_line="#F7DCC4",
            eyebrow="#B4520A", mark_wing="#E8731A", mark_tf="#13233F", head_bg="#13233F", head_fg="#FFFFFF",
            font_h="Archivo", font_link="Archivo:wght@500;600;700;800"),
}


def css(t):
    light_head = t["head_bg"] == "#FFFFFF"
    return f"""
*{{box-sizing:border-box}}
body{{margin:0;font-family:Inter,system-ui,sans-serif;color:#14213A;background:#fff;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}
h1,h2,h3,.h{{font-family:'{t['font_h']}',Inter,sans-serif;letter-spacing:.01em;margin:0}}
.wrap{{max-width:1280px;margin:0 auto;padding:0 24px}}
.btn{{display:inline-flex;align-items:center;justify-content:center;height:50px;padding:0 26px;font-weight:700;font-size:15px;
  letter-spacing:.04em;text-decoration:none;border-radius:2px;border:2px solid transparent;cursor:pointer;font-family:inherit}}
.btn-acc{{background:{t['acc']};color:{t['acc_text']}}}
.btn-acc:hover{{filter:brightness(1.08)}}
.btn-line{{border-color:currentColor;background:transparent}}
.btn-dark{{background:{t['dark']};color:#fff}}
.mock{{background:#FFF8D6;color:#5A4A00;font-size:13px;text-align:center;padding:8px 12px;border-bottom:1px solid #EADB8F}}
.mock a{{font-weight:700;margin:0 6px}}
.util{{background:{t['deep']};color:#D9DEE8;font-size:13px}}
.util .wrap{{display:flex;flex-wrap:wrap;gap:8px 20px;justify-content:space-between;padding-top:9px;padding-bottom:9px}}
.util a{{text-decoration:none;color:#D9DEE8}} .util .ph{{color:{t['acc_light']};font-weight:700}}
.util span.g{{display:flex;flex-wrap:wrap;gap:8px 20px}}
header{{background:{t['head_bg']};color:{t['head_fg']};{'border-bottom:1px solid #E2E6EE' if light_head else ''}}}
.hdr{{display:flex;flex-wrap:wrap;gap:20px 28px;align-items:center;justify-content:space-between;padding-top:18px;padding-bottom:18px}}
.brand{{display:flex;align-items:center;gap:14px;text-decoration:none}}
.brand b{{display:block;font-family:'{t['font_h']}',sans-serif;font-size:23px;letter-spacing:.08em;font-weight:700}}
.brand small{{display:block;font-size:12px;opacity:.8;letter-spacing:.04em}}
.search{{flex:1 1 340px;max-width:520px;display:flex}}
.search input{{flex:1;min-width:0;height:48px;border:{'1px solid #C9D0DC' if light_head else '0'};padding:0 14px;font:inherit;font-size:15px;border-radius:2px 0 0 2px}}
.search button{{height:48px;padding:0 22px;border:0;background:{t['acc']};color:{t['acc_text']};font-weight:700;font-size:14px;border-radius:0 2px 2px 0;font-family:inherit}}
nav{{border-top:1px solid {t['line']};{'background:'+t['dark']+';' if light_head else ''}}}
nav .wrap{{display:flex;flex-wrap:wrap;gap:0 28px;font-size:15px;font-weight:600}}
nav a{{color:#fff;text-decoration:none;padding:14px 0;border-bottom:3px solid transparent}}
nav a:hover{{border-bottom-color:{t['acc']}}}
nav a.svc{{color:{t['acc_light']}}}
.eyebrow{{font-size:13px;font-weight:700;letter-spacing:.14em;color:{t['eyebrow']}}}
.hero{{background:{t['dark']};color:#fff}}
.hero .eyebrow{{color:{t['acc_light']}}}
.hero h1{{font-size:clamp(36px,4.6vw,56px);line-height:1.06;margin:14px 0 18px;font-weight:700}}
.hero p{{font-size:18px;line-height:1.6;color:#D9DEE8;margin:0 0 30px;max-width:580px}}
.ctas{{display:flex;flex-wrap:wrap;gap:14px}}
.ph-box{{background:rgba(255,255,255,.06);border:1px dashed rgba(255,255,255,.3);display:flex;align-items:center;justify-content:center;
  color:rgba(255,255,255,.65);font-size:14px;text-align:center;padding:20px}}
.ph-light{{background:#EEF1F6;border:1px dashed #B8C2D3;color:#6B7A93}}
.trust{{background:{t['band']};border-bottom:1px solid {t['band_line']}}}
.trust .wrap{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px 24px;padding-top:22px;padding-bottom:22px;font-weight:600;font-size:15px}}
.trust div{{display:flex;gap:10px;align-items:center}} .trust i{{width:10px;height:10px;background:{t['acc']};flex:none}}
section.pad{{padding:68px 0}}
.sec-head{{text-align:center;margin-bottom:34px}} .sec-head h2{{font-size:36px;margin-bottom:8px}} .sec-head p{{color:#4A5568;margin:0;font-size:16px}}
.cats{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}}
.cat{{display:flex;flex-direction:column;border:1px solid #DCE1EA;text-decoration:none;border-radius:2px;overflow:hidden;background:#fff}}
.cat:hover{{border-color:{t['acc']}}}
.cat .im{{height:160px;display:flex;align-items:center;justify-content:center;background:#fff}}
.cat .im img{{max-height:130px;max-width:70%;object-fit:contain}}
.cat .im.ph-light{{border:0}}
.cat .tx{{padding:18px 20px 20px;border-top:4px solid {t['acc']};display:flex;flex-direction:column;gap:6px;flex:1}}
.cat .tx span{{font-family:'{t['font_h']}',sans-serif;font-size:23px;font-weight:600}}
.cat .tx em{{font-style:normal;font-size:14px;line-height:1.5;color:#4A5568}}
.grey{{background:#F7F8FA;border-top:1px solid #E6E9EF;border-bottom:1px solid #E6E9EF}}
.row-head{{display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:12px;margin-bottom:28px}}
.row-head h2{{font-size:36px}} .row-head a{{font-weight:700;font-size:15px;color:{t['eyebrow']}}}
.prods{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px}}
.prod{{background:#fff;border:1px solid #DCE1EA;border-radius:2px;display:flex;flex-direction:column}}
.prod .im{{height:180px;display:flex;align-items:center;justify-content:center;border-bottom:1px solid #EEF1F6;padding:14px}}
.prod .im img{{max-height:150px;max-width:100%;object-fit:contain}}
.prod .tx{{padding:16px;display:flex;flex-direction:column;gap:6px;flex:1}}
.prod .b{{font-size:12px;font-weight:700;color:{t['eyebrow']};letter-spacing:.06em}}
.prod .n{{font-size:15px;font-weight:600;line-height:1.35;min-height:2.7em}}
.prod .s{{font-size:12px;color:#6B7A93}}
.prod .btn{{margin-top:auto;height:44px;font-size:13px;width:100%}}
.svc-row{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:48px;align-items:center}}
.svc-row h2{{font-size:38px;margin:10px 0 14px;line-height:1.12}}
.svc-row p{{font-size:16px;line-height:1.65;color:#4A5568;margin:0 0 18px}}
.svc-list{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 24px;font-size:15px;font-weight:600;margin-bottom:26px}}
.svc-list span::before{{content:'';display:inline-block;width:8px;height:8px;background:{t['acc']};margin-right:10px;vertical-align:middle}}
.brands .wrap{{display:flex;flex-wrap:wrap;gap:14px 44px;align-items:center;justify-content:center;padding-top:28px;padding-bottom:28px;
  font-family:'{t['font_h']}',sans-serif;font-size:21px;font-weight:600;color:#6B7A93;letter-spacing:.06em}}
.brands{{border-top:1px solid #E6E9EF;border-bottom:1px solid #E6E9EF}}
.brands .lbl{{font-family:Inter,sans-serif;font-size:13px;font-weight:700;color:#14213A;letter-spacing:.12em}}
.acct{{background:{t['dark']};color:#fff;padding:44px 48px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between;border-radius:2px}}
.acct h2{{font-size:32px;margin-bottom:8px}} .acct p{{margin:0;color:#D9DEE8;font-size:16px;line-height:1.6}}
footer{{background:{t['deep']};color:#C9CFDB;font-size:14px}}
.fcols{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:32px;padding-top:52px;padding-bottom:30px}}
.fcols div{{display:flex;flex-direction:column;gap:10px}} .fcols a{{color:#C9CFDB;text-decoration:none}} .fcols a:hover{{color:#fff}}
.fcols .t{{font-family:'{t['font_h']}',sans-serif;color:{t['acc_light']};font-size:16px;font-weight:600;letter-spacing:.1em}}
.copy{{border-top:1px solid #1F2838;padding-top:18px;padding-bottom:22px;font-size:13px;color:#8A97AD}}
@media (max-width:1100px){{.prods{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
@media (max-width:900px){{.cats,.svc-row{{grid-template-columns:repeat(2,minmax(0,1fr))}}.fcols{{grid-template-columns:repeat(2,minmax(0,1fr))}}.svc-row{{grid-template-columns:1fr}}}}
@media (max-width:640px){{.cats,.prods{{grid-template-columns:repeat(2,minmax(0,1fr))}}.cats{{grid-template-columns:1fr}}.fcols{{grid-template-columns:1fr}}
  nav .wrap{{overflow-x:auto;flex-wrap:nowrap;white-space:nowrap}}.acct{{padding:30px 24px}}.hide-sm{{display:none}}
  .util .wrap>span.g:last-child{{display:none}}.util .wrap{{justify-content:center}}
  .hdr{{gap:12px;padding-top:12px;padding-bottom:12px}}.brand img{{width:130px;height:auto}}
  .hdr>.btn{{height:42px;padding:0 14px;font-size:13px}}.search{{order:3;flex:1 1 100%;max-width:none}}
  .mock{{font-size:11px;padding:6px 8px}}}}
"""


def hero(t):
    if t["hero"] == "split":
        return f"""<section class="hero"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:40px;align-items:center;padding-top:44px;padding-bottom:48px">
<div><div class="eyebrow">LONG BEACH, CALIFORNIA</div>
<h1>Supplies and service that keep your facility running.</h1>
<p>Commercial janitorial supplies, paper, PPE, food service and packaging, plus janitorial services, from one local team.  Request a quote on any item.</p>
<div class="ctas"><a class="btn btn-acc" href="#shop">SHOP SUPPLIES</a><a class="btn btn-line" style="color:#fff" href="#services">JANITORIAL SERVICES</a></div></div>
<div class="ph-box" style="height:380px">[PHOTO: TopFlight's own team, van or stocked shelves]</div>
</div></section>"""
    if t["hero"] == "search":
        chips = "".join(f'<a href="#shop" style="border:1px solid #3A3D44;color:#E6E8EC;padding:10px 16px;text-decoration:none;font-size:14px;font-weight:600;border-radius:2px">{c}</a>'
                        for c in ["Toilet tissue", "Roll towels", "Can liners", "Nitrile gloves", "Hand soap", "Disinfectants"])
        return f"""<section class="hero" style="background:#111214"><div class="wrap" style="padding-top:64px;padding-bottom:64px;text-align:center">
<div class="eyebrow">JANITORIAL SUPPLIES AND SERVICES  ·  LONG BEACH, CA</div>
<h1 style="max-width:900px;margin-left:auto;margin-right:auto">What does your facility need today?</h1>
<form class="search" role="search" style="max-width:760px;margin:0 auto 22px" onsubmit="return false"><label for="hs" style="position:absolute;left:-9999px">Search products</label>
<input id="hs" placeholder="Search by product, brand or SKU" style="height:60px;font-size:17px"><button style="height:60px;padding:0 30px;font-size:15px">SEARCH</button></form>
<div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-bottom:34px">{chips}</div>
<div class="ctas" style="justify-content:center"><a class="btn btn-acc" href="#quote">REQUEST A QUOTE</a><a class="btn btn-line" style="color:#fff" href="#services">JANITORIAL SERVICES</a></div>
</div></section>"""
    return f"""<section style="position:relative;background:#DDE3EC"><div class="ph-box ph-light" style="height:560px;border:0;align-items:flex-start;justify-content:flex-end;padding:24px 32px">[FULL-WIDTH PHOTO: facility or TopFlight crew at work]</div>
<div class="wrap" style="position:absolute;inset:0;display:flex;align-items:center">
<div style="background:#fff;max-width:620px;padding:44px 44px 40px;border-top:6px solid {t['acc']};box-shadow:0 18px 50px rgba(19,35,63,.18)">
<div class="eyebrow">LONG BEACH, CALIFORNIA</div>
<h1 style="font-size:clamp(34px,4vw,50px);line-height:1.06;margin:14px 0 16px;font-weight:800;color:{t['dark']}">Supplies and service that keep your facility running.</h1>
<p style="font-size:17px;line-height:1.6;color:#4A5568;margin:0 0 26px">Janitorial supplies, paper, PPE, food service and packaging, plus janitorial services, from one local team.</p>
<div class="ctas"><a class="btn btn-acc" href="#shop">SHOP SUPPLIES</a><a class="btn btn-dark" href="#services">JANITORIAL SERVICES</a></div>
</div></div></section>"""


def page(n):
    t = THEMES[n]
    others = " ".join(f'<a href="../topflight{i}/">{i}. {THEMES[i]["name"]}</a>' if i != n else f'<b style="margin:0 6px">{i}. {THEMES[i]["name"]}</b>' for i in THEMES)
    cats = "".join(
        f'<a class="cat" href="#"><div class="im{"" if img else " ph-light"}">'
        + (f'<img src="{IMG}{img}" alt="" loading="lazy">' if img else f'[PHOTO: {name.replace("&amp;", "&")}]')
        + f'</div><div class="tx"><span>{name}</span><em>{sub}</em></div></a>' for name, sub, img in CATS)
    prods = "".join(
        f'<div class="prod"><div class="im"><img src="{IMG}{img}" alt="{name}" loading="lazy"></div><div class="tx">'
        f'<span class="b">{b}</span><span class="n">{name}</span><span class="s">SKU {sku}</span>'
        f'<a class="btn {"btn-dark" if n != 2 else "btn-acc"}" href="#quote">REQUEST A QUOTE</a></div></div>' for b, name, sku, img in PRODUCTS)
    brands = "".join(f"<span>{b}</span>" for b in BRANDS)
    light_head = t["head_bg"] == "#FFFFFF"
    quote_btn_style = f"color:{t['dark']}" if light_head else f"color:{t['acc_light']};border-color:{t['acc']}"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>TopFlight Services | Mockup {n}: {t['name']}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={t['font_link']}&family=Oswald:wght@700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css(t)}</style></head>
<body>
<div class="mock">Redesign mockup for TopFlight Services.  Compare: {others} <a href="../topflight4/">4. With sample photos</a></div>
<div class="util"><div class="wrap"><span class="g"><a class="ph" href="tel:5626090525">562-609-0525</a><a href="mailto:info@topflight-services.com">info@topflight-services.com</a><span class="hide-sm">Long Beach, CA</span></span>
<span class="g"><a href="#">Log in</a><a href="#">Open an account</a><a href="#">Quote cart (0)</a><a href="#">Cart (0)</a></span></div></div>
<header><div class="wrap hdr"><a class="brand" href="#"><img src="{LOGO}" alt="TopFlight Services" width="183" height="84"></a>
{'' if t['hero']=='search' else '<form class="search" role="search" onsubmit="return false"><label for="q" style="position:absolute;left:-9999px">Search products</label><input id="q" placeholder="Search products or SKU"><button>SEARCH</button></form>'}
<a class="btn btn-line" style="{quote_btn_style}" href="#quote">REQUEST A QUOTE</a></div>
<nav><div class="wrap"><a href="#">Janitorial Supplies</a><a href="#">Skin &amp; Personal Care</a><a href="#">Food Service</a><a href="#">PPE</a><a href="#">Packaging</a><a class="svc" href="#services">Janitorial Services</a><a href="#">About</a><a href="#">Contact</a></div></nav></header>
{hero(t)}
<div class="trust"><div class="wrap"><div><i></i>Locally owned in Long Beach</div><div><i></i>Quote on any item</div><div><i></i>Account pricing available</div><div><i></i>Supplies and service, one call</div></div></div>
<section class="pad" id="shop"><div class="wrap"><div class="sec-head"><h2>Shop by category</h2><p>Everything a building needs, from the restroom to the loading dock.</p></div><div class="cats">{cats}</div></div></section>
<section class="pad grey"><div class="wrap"><div class="row-head"><h2>Customer favorites</h2><a href="#">View all products</a></div><div class="prods">{prods}</div></div></section>
<section class="pad" id="services"><div class="wrap svc-row"><div class="ph-box ph-light" style="height:340px">[PHOTO: TopFlight crew on a job site]</div>
<div><div class="eyebrow">JANITORIAL SERVICES</div><h2>The same team that stocks your supply closet can service your building.</h2>
<p>[2 to 3 sentences from Vinny: the services TopFlight offers, the kinds of facilities served, and the area covered.]</p>
<div class="svc-list"><span>[Service 1]</span><span>[Service 2]</span><span>[Service 3]</span><span>[Service 4]</span></div>
<a class="btn btn-dark" href="#quote">GET A SERVICE ESTIMATE</a></div></div></section>
<div class="brands"><div class="wrap"><span class="lbl">BRANDS WE CARRY</span>{brands}</div></div>
<section class="pad" id="quote"><div class="wrap"><div class="acct"><div style="flex:1 1 480px"><h2>Ordering for a business?</h2><p>Open an account for account pricing, saved order lists and fast reorders.</p></div>
<div class="ctas"><a class="btn btn-acc" href="#">OPEN AN ACCOUNT</a><a class="btn btn-line" style="color:#fff" href="tel:5626090525">CALL 562-609-0525</a></div></div></div></section>
<footer><div class="wrap fcols">
<div><span class="t">SHOP</span><a href="#">Janitorial Supplies</a><a href="#">Skin &amp; Personal Care</a><a href="#">Food Service</a><a href="#">PPE</a><a href="#">Packaging</a></div>
<div><span class="t">COMPANY</span><a href="#">About TopFlight</a><a href="#services">Janitorial Services</a><a href="#">Open an account</a><a href="#">Contact</a><a href="#">Safety data sheets</a></div>
<div><span class="t">CONTACT</span><span>PO Box 41733<br>Long Beach, CA 90853</span><a href="tel:5626090525" style="color:#fff;font-weight:700">562-609-0525</a><a href="mailto:info@topflight-services.com">info@topflight-services.com</a></div>
<div><span class="t">HOURS</span><span>[Monday to Friday hours]</span><span>[Service area]</span></div>
</div><div class="wrap copy">© 2026 TopFlight Services.  All rights reserved.</div></footer>
</body></html>
"""


# ---------- topflight4: Direction 1 with sample photos showing where Vinny's pictures go ----------
def with_photos(n=1):
    t = THEMES[n]
    h = page(n)
    tag = '<span class="tag">Sample image</span>'
    def ph(src, extra=""):
        return f'<div class="pic" style="{extra}"><img src="img/{src}" alt="">{tag}</div>'
    slides = ["van.svg", "shelves.svg", "crew.svg", "office.svg"]
    caps = ["Local delivery", "Stocked and ready", "Our crew", "Buildings we service"]
    show = ('<div class="slides" id="slides">' + "".join(
        f'<figure class="slide{" on" if i == 0 else ""}"><img src="img/{f}" alt=""><figcaption>{c}</figcaption>{tag}</figure>'
        for i, (f, c) in enumerate(zip(slides, caps)))
        + '<div class="dots">' + "".join(f'<button aria-label="Show photo {i+1}" class="{"on" if i == 0 else ""}"></button>' for i in range(len(slides))) + '</div></div>')
    h = h.replace('<div class="ph-box" style="height:380px">[PHOTO: TopFlight\'s own team, van or stocked shelves]</div>', show)
    h = h.replace('<div class="im ph-light">[PHOTO: Packaging]</div>', '<div class="im full">' + ph("packaging.svg") + '</div>')
    h = h.replace('<div class="im ph-light">[PHOTO: Janitorial Services]</div>', '<div class="im full">' + ph("restroom.svg") + '</div>')
    h = h.replace('<div class="ph-box ph-light" style="height:340px">[PHOTO: TopFlight crew on a job site]</div>', ph("crew.svg", "height:360px"))
    gallery = ('<section class="pad" style="padding-top:0"><div class="wrap"><div class="row-head"><h2>On the job</h2><span style="color:#4A5568">Real photos from Vinny go here.</span></div><div class="gal">'
               + "".join(ph(f) for f in ["van.svg", "crew.svg", "shelves.svg", "office.svg", "restroom.svg", "packaging.svg"]) + '</div></div></section>')
    h = h.replace('<div class="brands">', gallery + '<div class="brands">', 1)
    css_add = """
.pic{position:relative;overflow:hidden;width:100%;height:100%;background:#DCE6F2}.pic img{width:100%;height:100%;object-fit:cover;display:block}
.tag{position:absolute;top:10px;left:10px;background:rgba(8,20,42,.8);color:#fff;font-size:11px;font-weight:700;letter-spacing:.08em;padding:4px 8px;text-transform:uppercase}
.cat .im.full{padding:0;height:160px}
.gal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.gal .pic{aspect-ratio:3/2;height:auto}
.slides{position:relative;height:400px;overflow:hidden;background:#1B2E52}
.slide{position:absolute;inset:0;margin:0;opacity:0;transition:opacity .8s}.slide.on{opacity:1}.slide img{width:100%;height:100%;object-fit:cover;display:block}
.slide figcaption{position:absolute;left:0;bottom:0;background:ACCBG;color:ACCTX;font-weight:700;font-size:14px;letter-spacing:.06em;padding:10px 16px;text-transform:uppercase}
.dots{position:absolute;right:14px;bottom:14px;display:flex;gap:8px}.dots button{width:14px;height:14px;border:2px solid #fff;background:transparent;padding:0;cursor:pointer;border-radius:0}.dots button.on{background:#fff}
@media (max-width:900px){.gal{grid-template-columns:repeat(2,minmax(0,1fr))}.slides{height:300px}}
"""
    js = """<script>
(function(){var s=document.querySelectorAll('.slide'),d=document.querySelectorAll('.dots button'),i=0,t;
function go(n){s[i].classList.remove('on');d[i].classList.remove('on');i=(n+s.length)%s.length;s[i].classList.add('on');d[i].classList.add('on');}
function auto(){clearInterval(t);t=setInterval(function(){go(i+1)},5000);}
d.forEach(function(b,n){b.addEventListener('click',function(){go(n);auto();});});auto();})();
</script>"""
    css_add = css_add.replace('ACCBG', t['acc']).replace('ACCTX', t['acc_text'])
    h = h.replace('</style></head>', css_add + '</style></head>', 1).replace('</body>', js + '</body>', 1)
    if n != 1:
        return h.replace('Real photos from Vinny go here.', 'Real photos from Vinny go here.')
    h = h.replace('Mockup 1: Navy and Gold', 'Mockup 4: Navy and Gold with sample photos')
    h = h.replace('<b style="margin:0 6px">1. Navy and Gold</b>', '<a href="../topflight1/">1. Navy and Gold</a>')
    h = h.replace('<a href="../topflight4/">4. With sample photos</a>', '<b style="margin:0 6px">4. With sample photos</b>', 1)
    return h


if __name__ == "__main__":
    for i in THEMES:
        d = ROOT / f"topflight{i}"; d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(i), encoding="utf-8")
    (ROOT / "topflight2" / "index.html").write_text(with_photos(2), encoding="utf-8")
    (ROOT / "topflight4").mkdir(exist_ok=True)
    (ROOT / "topflight4" / "index.html").write_text(with_photos(), encoding="utf-8")
    print("built topflight1-4")
