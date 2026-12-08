"""Static site generator for www.tworld.cc (EN at /, AR at /ar/). Run: python3 _build/build.py"""
import os, html, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHONE_SAAD, PHONE_YAZEN = "+964 770 399 3247", "+964 770 692 0939"
EMAIL = "sjabar@tworld.cc"
LI = "https://www.linkedin.com/company/technology-world-iraq"

PAGES = ["index", "about", "services", "projects", "hse", "certifications", "team", "careers", "contact"]
NAV = {"index": ("Home", "الرئيسية"), "about": ("About", "من نحن"), "services": ("Services", "الخدمات"), "projects": ("Projects", "المشاريع"),
       "hse": ("HSE & Quality", "السلامة والجودة"), "certifications": ("Certifications", "التسجيلات"), "team": ("Team", "فريقنا"),
       "careers": ("Careers", "الوظائف"), "contact": ("Contact", "تواصل معنا")}

L = lambda lang, en, ar: ar if lang == "ar" else en

CSS = """
:root{--navy:#0F2B46;--blue:#1F5FA8;--red:#C62F2B;--glass:#B9D7F0;--mist:#EEF3F9;--ink:#1B2430;--muted:#4A5666;--line:#DDE3EA;--wrap:1180px;
--head:'Archivo',system-ui,sans-serif;--body:'Inter',system-ui,sans-serif}
html[lang=ar]{--head:'IBM Plex Sans Arabic',Tahoma,sans-serif;--body:'IBM Plex Sans Arabic',Tahoma,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;font-family:var(--body);font-size:17px;line-height:1.65;color:var(--ink);background:#fff}
img{display:block;max-width:100%}a{color:var(--blue)}:focus-visible{outline:3px solid var(--red);outline-offset:3px}
.wrap{max-width:var(--wrap);margin:0 auto;padding:0 24px}
h1,h2,h3{font-family:var(--head);color:var(--navy);line-height:1.12;margin:0}
h1{font-size:clamp(38px,5.2vw,68px);font-weight:800}h2{font-size:clamp(30px,3.6vw,44px);font-weight:800}h3{font-size:20px;font-weight:700}
html[lang=ar] h1,html[lang=ar] h2{font-weight:700;line-height:1.3}
p{margin:0 0 1em}.lead{font-size:19px;color:var(--muted);max-width:64ch}
.kicker{display:flex;align-items:center;gap:12px;font-size:13px;font-weight:600;letter-spacing:2.5px;text-transform:uppercase;color:var(--blue);margin-bottom:14px}
html[lang=ar] .kicker{letter-spacing:0;font-size:15px}
.kicker:before{content:"";width:28px;height:4px;background:var(--red)}
.skip{position:absolute;inset-inline-start:-999px}.skip:focus{inset-inline-start:12px;top:12px;z-index:99;background:#fff;padding:8px 12px}
header.top{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;gap:20px;height:74px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--navy)}
.brand img{width:44px;height:44px}.brand b{font-family:'Archivo',sans-serif;font-weight:800;font-size:17px;line-height:1.1;display:block;letter-spacing:.3px}
.brand small{display:block;font-size:11.5px;color:var(--muted);font-family:'Inter',sans-serif}
nav.main{margin-inline-start:auto;display:flex;gap:18px;align-items:center}
nav.main a{text-decoration:none;color:var(--ink);font-weight:500;font-size:15px;white-space:nowrap}
nav.main a[aria-current=page]{color:var(--blue);box-shadow:inset 0 -2px 0 var(--red)}
nav.main a:hover{color:var(--blue)}
.lang{border:1px solid var(--line);border-radius:4px;padding:6px 10px;text-decoration:none;font-weight:600;font-size:14px;color:var(--navy)}
.menu-btn{display:none;margin-inline-start:auto;background:none;border:1px solid var(--line);border-radius:4px;padding:8px 12px;font:inherit;color:var(--navy)}
@media (max-width:1080px){nav.main{display:none;position:absolute;top:74px;inset-inline:0;background:#fff;flex-direction:column;align-items:stretch;padding:12px 24px 20px;border-bottom:1px solid var(--line);gap:0}
nav.main.open{display:flex}nav.main a{padding:12px 0;border-bottom:1px solid var(--line)}.menu-btn{display:block}}
.hero{position:relative;color:#fff;background:var(--navy);overflow:hidden}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero:before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(15,43,70,.95),rgba(15,43,70,.78) 45%,rgba(15,43,70,.25))}
html[dir=rtl] .hero:before{background:linear-gradient(270deg,rgba(15,43,70,.95),rgba(15,43,70,.78) 45%,rgba(15,43,70,.25))}
.hero .wrap{position:relative;z-index:2;padding-top:120px;padding-bottom:64px}
.hero h1{color:#fff;max-width:15ch}.hero p{color:#D6E2EE;font-size:20px;max-width:46ch;margin-top:20px}
.hero.small .wrap{padding-top:84px;padding-bottom:56px}.hero.small h1{font-size:clamp(34px,4.4vw,56px);max-width:22ch}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:30px}
.btn{display:inline-block;padding:13px 22px;border-radius:4px;font-weight:600;text-decoration:none;font-size:16px}
.btn.red{background:var(--red);color:#fff}.btn.red:hover{background:#A92623}
.btn.glass{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.45);color:#fff;backdrop-filter:blur(6px)}
.btn.navy{background:var(--navy);color:#fff}.btn.line{border:1.5px solid var(--navy);color:var(--navy)}
.facts{position:relative;z-index:2;background:rgba(10,30,50,.7);backdrop-filter:blur(6px);border-top:1px solid rgba(255,255,255,.18)}
.facts .wrap{display:grid;grid-template-columns:repeat(4,1fr)}
.facts div{padding:22px 18px;border-inline-start:1px solid rgba(255,255,255,.16)}.facts div:first-child{border:0;padding-inline-start:0}
.facts strong{display:block;font-family:'Archivo',sans-serif;font-size:36px;font-weight:800;color:#fff;line-height:1.1}
.facts span{color:#A9BDD1;font-size:14px}
section{padding:88px 0}section.alt{background:var(--mist)}section.dark{background:var(--navy);color:#DCE6F2}section.dark h2,section.dark h3{color:#fff}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}
.card{background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.card img{aspect-ratio:3/2;object-fit:cover;width:100%}.card .in{padding:18px 20px 22px}.card p{font-size:15.5px;color:var(--muted);margin:6px 0 0}
.glasscard{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:8px;padding:22px;backdrop-filter:blur(6px)}
.li{position:relative;padding-inline-start:18px;margin:0 0 8px;color:inherit}
.li:before{content:"";position:absolute;inset-inline-start:0;top:.62em;width:7px;height:7px;background:var(--red);transform:rotate(45deg)}
figure{margin:0}figure img{border-radius:8px;width:100%;object-fit:cover}figcaption{font-size:14px;color:var(--muted);margin-top:8px}
.timeline{list-style:none;padding:0;margin:24px 0 0;border-inline-start:2px solid var(--blue)}
.timeline li{position:relative;padding:0 0 22px;padding-inline-start:26px}
.timeline li:before{content:"";position:absolute;inset-inline-start:-8px;top:7px;width:12px;height:12px;border-radius:50%;background:#fff;border:2px solid var(--blue)}
.timeline b{display:block;font-family:'Archivo',sans-serif;font-size:20px;color:var(--navy)}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 24px}
.filters button{font:inherit;font-size:15px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 16px;cursor:pointer;color:var(--ink)}
.filters button[aria-pressed=true]{background:var(--navy);color:#fff;border-color:var(--navy)}
.reg{width:100%;border-collapse:collapse;font-size:15.5px}
.reg th{background:var(--navy);color:#fff;text-align:start;padding:11px 12px;font-weight:600;font-size:14px}
.reg td{padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:middle}
.reg td.y{font-weight:700;color:var(--navy);white-space:nowrap}.reg img{width:96px;height:62px;object-fit:cover;border-radius:4px}
.tag{display:inline-block;font-size:12px;font-weight:700;color:#fff;padding:3px 8px;border-radius:3px;white-space:nowrap}
.t-oil{background:var(--navy)}.t-power{background:var(--blue)}.t-water{background:#2D8A8A}.t-ind{background:#8A5A1F}
.table-wrap{overflow-x:auto}
@media (max-width:700px){.reg.proj thead{display:none}.reg.proj,.reg.proj tbody,.reg.proj tr,.reg.proj td{display:block;width:100%}.reg.proj tr{padding:14px 0;border-bottom:1px solid var(--line)}.reg.proj tr[hidden]{display:none}.reg.proj td{border:0;padding:2px 0}.reg.proj td:empty,.reg.proj td.img{display:none}}
.quote{background:var(--red);color:#fff;border-radius:8px;padding:28px 30px;font-family:var(--head);font-weight:800;font-size:clamp(22px,2.6vw,30px);line-height:1.3}
.org{display:flex;flex-direction:column;align-items:center}
.org .b{background:#fff;border:1.5px solid var(--blue);border-radius:6px;padding:12px 16px;text-align:center;font-weight:600;color:var(--navy);min-width:220px}
.org .b.top{background:var(--navy);color:#fff;border-color:var(--navy)}.org .b.mid{background:var(--blue);color:#fff}.org .b.hse{border-color:var(--red)}
.org .v{width:2px;height:20px;background:var(--blue)}.org .row{display:flex;gap:28px;flex-wrap:wrap;justify-content:center;position:relative}
.org .row>div{display:flex;flex-direction:column;align-items:center}
.org .h{height:2px;background:var(--blue);width:min(560px,80%)}
.dl{display:flex;align-items:center;gap:16px;padding:18px 20px;border:1px solid var(--line);border-radius:8px;text-decoration:none;color:var(--ink);background:#fff}
.dl:hover{border-color:var(--blue)}.dl .ic{flex:0 0 46px;height:46px;border-radius:6px;background:var(--red);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px;font-family:'Inter',sans-serif}
.dl b{display:block;color:var(--navy)}.dl small{color:var(--muted)}
.status{font-size:13px;font-weight:700;padding:3px 9px;border-radius:999px;white-space:nowrap}
.s-ok{background:#D5EDD8;color:#1E5B2A}.s-prog{background:#FCE7B2;color:#6B4E00}.s-plan{background:#E4ECF4;color:#1F3B5A}
.cta{background:linear-gradient(120deg,var(--navy),#16406A);color:#fff;border-radius:10px;padding:44px;display:flex;gap:28px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.cta h2{color:#fff;font-size:clamp(26px,3vw,36px)}.cta p{color:#C9D7E8;margin:8px 0 0}
.contact-list{list-style:none;padding:0;margin:0}.contact-list li{padding:14px 0;border-bottom:1px solid var(--line)}
.contact-list small{display:block;color:var(--muted);font-size:13px;text-transform:uppercase;letter-spacing:1.5px}
html[lang=ar] .contact-list small{letter-spacing:0;text-transform:none}
.contact-list a,.contact-list span{font-size:19px;font-weight:600;color:var(--navy);text-decoration:none}
.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}
form.enq{display:grid;gap:14px}form.enq label{font-weight:600;font-size:14px;color:var(--navy)}
form.enq input,form.enq textarea,form.enq select{width:100%;font:inherit;padding:11px 12px;border:1px solid #B9C4D0;border-radius:4px;margin-top:4px}
footer{background:#0A1F33;color:#A9BDD1;padding:56px 0 28px;font-size:15px}
footer .cols{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:40px}footer a{color:#DCE6F2;text-decoration:none}footer a:hover{text-decoration:underline}
footer h3{color:#fff;font-size:16px;margin-bottom:12px}footer ul{list-style:none;padding:0;margin:0}footer li{margin:0 0 6px}
footer .legal{border-top:1px solid #23415F;margin-top:36px;padding-top:18px;font-size:13.5px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
@media (max-width:900px){.grid2,.grid3,.grid4,footer .cols{grid-template-columns:1fr}.facts .wrap{grid-template-columns:1fr 1fr}.facts div:nth-child(3){border:0;padding-inline-start:0}
section{padding:64px 0}.hero .wrap{padding-top:80px}.cta{padding:28px}.reg .img{display:none}}
"""

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Inter:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">'


def url(lang, page):
    base = "/ar/" if lang == "ar" else "/"
    return base if page == "index" else f"{base}{page}.html"


def li(items):
    return "".join(f'<p class="li">{x}</p>' for x in items)


def shell(lang, page, title, desc, body):
    other = "en" if lang == "ar" else "ar"
    nav = "".join(f'<a href="{url(lang, p)}"{" aria-current=page" if p == page else ""}>{L(lang, *NAV[p])}</a>' for p in PAGES)
    t = f"{title} | " + L(lang, "Technology World Co.", "شركة عالم التكنلوجيا") if page != "index" else title
    canon = "https://www.tworld.cc" + url(lang, page)
    alt_en = "https://www.tworld.cc" + url("en", page); alt_ar = "https://www.tworld.cc" + url("ar", page)
    foot_links = "".join(f'<li><a href="{url(lang, p)}">{L(lang, *NAV[p])}</a></li>' for p in PAGES[1:])
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}"><link rel="alternate" hreflang="en" href="{alt_en}"><link rel="alternate" hreflang="ar" href="{alt_ar}"><link rel="alternate" hreflang="x-default" href="{alt_en}">
<meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:title" content="{html.escape(t)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://www.tworld.cc/og.jpg?v=4"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="627"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="/assets/site.css?v=1">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "Technology World Company Ltd", "alternateName": "شركة عالم التكنلوجيا", "url": "https://www.tworld.cc", "logo": "https://www.tworld.cc/tw-logo-400.png", "foundingDate": "2011", "email": EMAIL, "telephone": [PHONE_SAAD, PHONE_YAZEN], "address": {"@type": "PostalAddress", "streetAddress": "MRF 4 Towers", "addressLocality": "Erbil", "addressRegion": "Kurdistan Region", "addressCountry": "IQ"}, "sameAs": [LI]}, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{L(lang, "Skip to content", "انتقل إلى المحتوى")}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{url(lang, 'index')}"><img src="/assets/img/tw-mark.svg" alt="" width="44" height="44"><span><b>TECHNOLOGY WORLD</b><small>{L(lang, "Electro-Mechanical Contracting", "للمقاولات الكهربائية والميكانيكية")}</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">{L(lang, "Menu", "القائمة")}</button>
<nav class="main" id="nav" aria-label="{L(lang, 'Main', 'القائمة الرئيسية')}">{nav}<a class="lang" href="{url(other, page)}" hreflang="{other}" lang="{other}">{'العربية' if other == 'ar' else 'English'}</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div class="cols">
<div><img src="/assets/img/tw-logo-white.svg" alt="Technology World Company Ltd" style="width:230px;margin-bottom:16px">
<p>{L(lang, "Mechanical, electrical and instrumentation construction and commissioning for Iraq's power and oil sectors.", "إنشاء وتشغيل الأعمال الميكانيكية والكهربائية والآلات الدقيقة لقطاعي الطاقة والنفط في العراق.")}</p></div>
<div><h3>{L(lang, "Pages", "الصفحات")}</h3><ul>{foot_links}</ul></div>
<div><h3>{L(lang, "Contact", "تواصل معنا")}</h3><ul>
<li><a href="tel:+9647703993247" class="ltr">{PHONE_SAAD}</a></li><li><a href="tel:+9647706920939" class="ltr">{PHONE_YAZEN}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{L(lang, "MRF 4 Towers, Erbil, Kurdistan Region, Iraq", "أبراج MRF 4، أربيل، إقليم كوردستان، العراق")}</li>
<li><a href="{LI}" rel="noopener">LinkedIn</a></li></ul></div>
</div>
<div class="legal"><span>© <span id="yr">2026</span> {L(lang, "Technology World Company Ltd", "شركة عالم التكنلوجيا للمقاولات الكهربائية والميكانيكية والتجارة المحدودة")}</span><span>{L(lang, "Founded 2011 · Erbil, Iraq", "تأسست 2011 · أربيل، العراق")}</span></div>
</div></footer>
<script>
document.getElementById('yr').textContent=new Date().getFullYear();
const mb=document.querySelector('.menu-btn'),nv=document.getElementById('nav');
mb.addEventListener('click',()=>{{const o=nv.classList.toggle('open');mb.setAttribute('aria-expanded',o)}});
document.querySelectorAll('.filters button').forEach(b=>b.addEventListener('click',()=>{{
 document.querySelectorAll('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));
 const f=b.dataset.f;document.querySelectorAll('.reg tbody tr').forEach(r=>r.hidden=!(f==='all'||r.dataset.s===f));}}));
</script>
</body>
</html>
"""


HERO_POS = {"team.jpg": "50% 15%", "svc-manpower.jpg": "50% 38%", "eq-pumps.jpg": "50% 55%"}  # keep faces in frame


def hero(lang, img, kicker, title, sub, small=True, extra=""):
    pos = f' style="object-position:{HERO_POS[img]}"' if img in HERO_POS else ""
    return f"""<section class="hero{' small' if small else ''}" style="padding:0"><img src="/{img}" alt="" fetchpriority="high"{pos}>
<div class="wrap"><div class="kicker" style="color:#9DBBE0">{kicker}</div><h1>{title}</h1><p>{sub}</p>{extra}</div></section>"""


def cta(lang):
    return f"""<section><div class="wrap"><div class="cta"><div><h2>{L(lang, "Have a project coming up?", "هل لديكم مشروع قادم؟")}</h2>
<p>{L(lang, "Ask for a quotation or our prequalification documents.", "اطلب عرض سعر أو ملف التأهيل المسبق.")}</p></div>
<div class="actions" style="margin:0"><a class="btn red" href="{url(lang, 'contact')}">{L(lang, "Contact us", "تواصل معنا")}</a>
<a class="btn glass" href="/assets/docs/TW_Company_Profile_{'AR' if lang == 'ar' else 'EN'}.pdf" download>{L(lang, "Download company profile (PDF)", "تحميل الملف التعريفي (PDF)")}</a></div></div></div></section>"""


SVCS = [("svc-engineering.jpg", ("Engineering & planning", "الهندسة والتخطيط"), ("Feasibility, detailed design, calculations, and licensed planning and scheduling.", "دراسات الجدوى والتصميم التفصيلي والحسابات، والتخطيط والجدولة ببرامج مرخّصة.")),
        ("svc-procurement.jpg", ("Procurement", "التجهيز"), ("Sourcing, vendor management and on-time delivery of materials and equipment.", "توفير المواد والمعدات وإدارة الموردين والتسليم في الوقت المحدد.")),
        ("svc-construction.jpg", ("Construction", "الإنشاء"), ("Civil works, steel structures, piping, and mechanical, electrical and instrumentation installation.", "الأعمال المدنية والهياكل الحديدية والأنابيب ونصب الأنظمة الميكانيكية والكهربائية والآلات الدقيقة.")),
        ("svc-commissioning.jpg", ("Pre-commissioning & commissioning", "ما قبل التشغيل والتشغيل"), ("Electrical, instrumentation and mechanical systems: checks, loop tests, pressure tests, energisation, commissioning and handover.", "أنظمة الكهرباء والآلات الدقيقة والميكانيك: الفحوصات وفحص الحلقات وفحص الضغط والتغذية والتشغيل التجريبي والتسليم.")),
        ("svc-rotating.jpg", ("Rotating equipment", "المعدات الدوّارة"), ("Installation, laser alignment, run tests and overhaul of pumps, compressors and turbines.", "نصب ومحاذاة بالليزر واختبارات تشغيل وعَمرة المضخات والكابسات والتوربينات.")),
        ("svc-maintenance.jpg", ("Maintenance", "الصيانة"), ("Preventive and corrective maintenance, shutdown support and plant rehabilitation.", "الصيانة الوقائية والتصحيحية ودعم التوقفات وإعادة تأهيل المحطات.")),
        ("svc-manpower.jpg", ("Manpower supply", "تجهيز الكوادر"), ("Engineers, supervisors, technicians and skilled crews for projects and shutdowns.", "مهندسون ومشرفون وفنيون وفرق ماهرة للمشاريع والتوقفات."))]

REG = [("2023–24", ("Water Injection Project: mechanical, E&I construction and commissioning", "مشروع حقن الماء: إنشاء وتشغيل الميكانيك والكهرباء والآلات الدقيقة"), ("Kurdistan Region", "إقليم كوردستان"), ("KAR Group", "مجموعة كار"), "oil", "pr-waterinj.jpg"),
       ("2022", ("Nada new factory, construction works", "مصنع ندى الجديد، أعمال إنشائية"), ("Iraq", "العراق"), ("Nada Factory", "مصنع ندى"), "ind", "pr-nada.jpg"),
       ("2019–21", ("Al-Muthanna, Al-Shatra and Al-Hilla 400/132 kV substations — construction, pre-commissioning & commissioning", "محطات تحويل 400/132 ك.ف في المثنى والشطرة والحلة — إنشاء وما قبل التشغيل والتشغيل"), ("Southern Iraq", "جنوب العراق"), ("Elsewedy Electric", "السويدي إلكتريك"), "power", "pr-elsewedy.jpg"),
       ("2019", ("Amine Unit-2, Khormala Dome — construction, pre-commissioning & commissioning", "وحدة الأمين-2، قبة خورمالة — إنشاء وما قبل التشغيل والتشغيل"), ("Erbil", "أربيل"), ("KAR Group", "مجموعة كار"), "oil", "pr-amine2.jpg"),
       ("2018", ("Shekhan construction contract", "عقد إنشاءات الشيخان"), ("Kurdistan Region", "إقليم كوردستان"), ("KAR Group", "مجموعة كار"), "oil", "pr-shekhan.jpg"),
       ("2018", ("Aldanon new factory, construction works", "مصنع الدانون الجديد، أعمال إنشائية"), ("Iraq", "العراق"), ("Aldanon Co.", "شركة الدانون"), "ind", "pr-aldanon.jpg"),
       ("2017", ("Amine Unit-1, Khormala Dome — construction, pre-commissioning & commissioning", "وحدة الأمين-1، قبة خورمالة — إنشاء وما قبل التشغيل والتشغيل"), ("Erbil", "أربيل"), ("KAR Group", "مجموعة كار"), "oil", "pr-amine1.jpg"),
       ("2014", ("New Taza Power Plant", "محطة تازة الجديدة"), ("Kirkuk", "كركوك"), ("", ""), "power", "pr-newtaza.jpg"),
       ("2013–14", ("Rumaila Gas Power Plant, 1,450 MW", "محطة الرميلة الغازية، 1450 ميغاواط"), ("Basra", "البصرة"), ("", ""), "power", "pr-rumaila.jpg"),
       ("2013", ("Erbil Refinery Stage 3 — construction, pre-commissioning & commissioning", "مصفى أربيل المرحلة 3 — إنشاء وما قبل التشغيل والتشغيل"), ("Erbil", "أربيل"), ("", ""), "oil", "pr-erbilref-units.jpg"),
       ("2011–13", ("Erbil Refinery Stages 1 and 2 — construction, pre-commissioning & commissioning", "مصفى أربيل المرحلتان 1 و2 — إنشاء وما قبل التشغيل والتشغيل"), ("Erbil", "أربيل"), ("", ""), "oil", "pr-compressor.jpg"),
       ("2010–17", ("Erbil Refinery Units 2, 3, 4 and 5 (A, B, C) — construction, pre-commissioning & commissioning", "مصفى أربيل الوحدات 2 و3 و4 و5 (A وB وC) — إنشاء وما قبل التشغيل والتشغيل"), ("Erbil", "أربيل"), ("", ""), "oil", "pr-erbilref-units.jpg"),
       ("2010–11", ("Civil works for 30-ton boiler, Baiji Refinery", "أعمال مدنية لمرجل 30 طن، مصفى بيجي"), ("Baiji", "بيجي"), ("North Refineries Co.", "شركة مصافي الشمال"), "oil", "pr-baiji.jpg"),
       ("2009–10", ("Sulaymaniyah Gas Power Plant", "محطة السليمانية الغازية"), ("Sulaymaniyah", "السليمانية"), ("", ""), "power", "pr-sulaymaniyah.jpg"),
       ("2009–10", ("Steel structure, firefighting truck loading area", "هيكل حديدي، منطقة تحميل صهاريج الإطفاء"), ("Iraq", "العراق"), ("North Refineries Co.", "شركة مصافي الشمال"), "oil", "pr-nrc-steel.jpg"),
       ("2007–08", ("Erection of 9 storage tanks, 300,000 m³", "نصب 9 خزانات بسعة 300,000 م³"), ("Iraq", "العراق"), ("North Refineries Co.", "شركة مصافي الشمال"), "oil", "pr-nrc-tanks.jpg"),
       ("2007–08", ("Rehabilitation of Mullah Power Plant", "إعادة تأهيل محطة كهرباء الملا"), ("Kirkuk", "كركوك"), ("", ""), "power", "pr-mullah.jpg"),
       ("2007", ("Kirkuk Water Treatment Plant", "محطة معالجة مياه كركوك"), ("Kirkuk", "كركوك"), ("", ""), "water", "pr-kirkukwater.jpg"),
       ("2006–07", ("Erbil Gas Power Station, 500 MVA", "محطة أربيل الغازية، 500 م.ف.أ"), ("Erbil", "أربيل"), ("", ""), "power", "pr-erbilgas.jpg"),
       ("2005", ("South of Baghdad Gas Power Station, 16 × 25 MVA", "محطة جنوب بغداد الغازية، 16 × 25 م.ف.أ"), ("Baghdad", "بغداد"), ("", ""), "power", "pr-southbaghdad.jpg"),
       ("2004–05", ("Taza Power Plant", "محطة تازة"), ("Kirkuk", "كركوك"), ("", ""), "power", "pr-taza.jpg")]
SECT = {"oil": ("Oil & gas", "نفط وغاز"), "power": ("Power", "طاقة"), "water": ("Water", "مياه"), "ind": ("Industrial", "صناعي")}

CLIENTS = [("Ministry of Electricity", "وزارة الكهرباء"), ("Ministry of Oil", "وزارة النفط"), ("KAR Group", "مجموعة كار"), ("Bechtel", "بكتل"), ("Hyundai Engineering", "هيونداي للهندسة"),
           ("Siemens Westinghouse", "سيمنز وستنجهاوس"), ("Elsewedy Electric", "السويدي إلكتريك"), ("Dana Gas", "دانة غاز"), ("Weatherford", "ويذرفورد"), ("BHEL", "BHEL"), ("POSCO", "بوسكو"), ("North Refineries Co.", "شركة مصافي الشمال")]


def p_index(lang):
    facts = [("20+", L(lang, "years of team experience since 2004", "سنة خبرة للفريق منذ 2004")), ("21", L(lang, "major projects delivered", "مشروعاً كبيراً منجزاً")),
             ("19", L(lang, "clients served", "عميلاً خدمناهم")), ("2011", L(lang, "Technology World founded", "تأسيس عالم التكنلوجيا"))]
    fx = "".join(f'<div><strong class="ltr">{a}</strong><span>{b}</span></div>' for a, b in facts)
    svc = "".join(f'<a class="card" href="{url(lang, "services")}" style="text-decoration:none;color:inherit"><img src="/{i}" alt="{html.escape(L(lang, *t))}" loading="lazy"><div class="in"><h3>{L(lang, *t)}</h3><p>{L(lang, *d)}</p></div></a>' for i, t, d in SVCS[2:5])
    feat = "".join(f'<figure><img src="/{im}" alt="{html.escape(L(lang, *n))}" loading="lazy" style="aspect-ratio:4/3"><figcaption><b style="color:var(--navy)">{L(lang, *n)}</b><br>{L(lang, *c) or ""} · <span class="ltr">{y}</span></figcaption></figure>' for y, n, loc, c, s, im in [REG[0], REG[2], REG[8]])
    cl = " · ".join(L(lang, *c) for c in CLIENTS)
    body = f"""<section class="hero" style="padding:0"><img src="/hero.jpg" alt="" fetchpriority="high">
<div class="wrap"><div class="kicker" style="color:#9DBBE0">{L(lang, "Electro-mechanical contractor · Iraq", "مقاول كهروميكانيكي · العراق")}</div>
<h1>{L(lang, "Power. Oil. Built and commissioned.", "طاقة. نفط. نبنيها ونسلّمها للتشغيل.")}</h1>
<p>{L(lang, "Mechanical, electrical and instrumentation construction, pre-commissioning and commissioning for power stations, refineries, substations and water plants across Iraq.", "إنشاء الأعمال الميكانيكية والكهربائية والآلات الدقيقة وما قبل التشغيل والتشغيل لمحطات الطاقة والمصافي ومحطات التحويل ومحطات المياه في عموم العراق.")}</p>
<div class="actions"><a class="btn red" href="{url(lang, 'contact')}">{L(lang, "Request a quotation", "اطلب عرض سعر")}</a><a class="btn glass" href="{url(lang, 'projects')}">{L(lang, "See our projects", "شاهد مشاريعنا")}</a></div></div>
<div class="facts"><div class="wrap">{fx}</div></div></section>
<section><div class="wrap grid2"><div><div class="kicker">{L(lang, "About us", "من نحن")}</div><h2>{L(lang, "Two specialist firms, one contractor", "شركتان متخصصتان، مقاول واحد")}</h2></div>
<div><p class="lead">{L(lang, "Technology World combines rotating-equipment expertise with power and oil construction. Since 2004 our team has worked for ministries, national operators and international EPC contractors from Basra to Kurdistan.", "تجمع عالم التكنلوجيا بين خبرة المعدات الدوّارة وإنشاءات الطاقة والنفط. منذ 2004 عمل فريقنا مع الوزارات والمشغّلين الوطنيين ومقاولي EPC العالميين من البصرة إلى كوردستان.")}</p>
<a class="btn line" href="{url(lang, 'about')}">{L(lang, "Our story", "قصتنا")}</a></div></div></section>
<section class="alt"><div class="wrap"><div class="kicker">{L(lang, "Services", "الخدمات")}</div><h2 style="margin-bottom:32px">{L(lang, "From design to commissioning", "من التصميم إلى التسليم")}</h2>
<div class="grid3">{svc}</div><p style="margin-top:24px"><a href="{url(lang, 'services')}">{L(lang, "All services →", "كل الخدمات ←")}</a></p></div></section>
<section><div class="wrap"><div class="kicker">{L(lang, "Projects", "المشاريع")}</div><h2 style="margin-bottom:32px">{L(lang, "Recent and landmark projects", "مشاريع حديثة ومميزة")}</h2>
<div class="grid3">{feat}</div><p style="margin-top:24px"><a href="{url(lang, 'projects')}">{L(lang, "Full project register →", "سجل المشاريع الكامل ←")}</a></p></div></section>
<section class="dark"><div class="wrap"><div class="kicker" style="color:#9DBBE0">{L(lang, "Clients", "العملاء")}</div><h2>{L(lang, "Trusted by ministries, operators and global EPCs", "موضع ثقة الوزارات والمشغّلين ومقاولي EPC العالميين")}</h2>
<p style="margin-top:20px;font-size:19px">{cl}</p></div></section>
{cta(lang)}"""
    return L(lang, "Technology World Co. — Electro-Mechanical Contracting, Iraq", "شركة عالم التكنلوجيا — مقاولات كهروميكانيكية، العراق"), L(lang, "Mechanical, electrical and instrumentation construction and commissioning for Iraq's power and oil sectors.", "إنشاء وتشغيل الأعمال الميكانيكية والكهربائية والآلات الدقيقة لقطاعي الطاقة والنفط في العراق."), body


def p_about(lang):
    tl = [("2006", L(lang, "Omar Emad El Din co-founds UniTech and manages its projects until 2016.", "شارك عمر عماد الدين في تأسيس شركة يونيتك، وتولّى إدارة مشاريعها حتى عام 2016.")),
          ("2011", L(lang, "Saad Abdul-Jabbar registers Technology World, specialising in alignment, installation and maintenance of pumps, compressors and turbines.", "سجّل سعد عبد الجبار شركة عالم التكنلوجيا المتخصصة في محاذاة المضخات والكابسات والتوربينات ونصبها وصيانتها.")),
          ("2017", L(lang, "Omar Emad El Din founds Wide Gate Tech for power and oil construction and E/M/I testing.", "أسّس عمر عماد الدين شركة وايد غيت تك لإنشاءات الطاقة والنفط وفحوصات الكهرباء والميكانيك والآلات الدقيقة.")),
          (L(lang, "Today", "اليوم"), L(lang, "Both companies operate as one contractor: Technology World Co.", "تعمل الشركتان اليوم كياناً واحداً باسم شركة عالم التكنلوجيا."))]
    t = "".join(f'<li><b>{a}</b>{b}</li>' for a, b in tl)
    vals = [(("Innovation", "الابتكار"), ("Innovative and sustainable solutions for our clients' evolving needs.", "حلول مبتكرة ومستدامة لاحتياجات عملائنا المتجددة.")),
            (("Excellence", "التميّز"), ("Continuous improvement through our people, processes and technology.", "التحسين المستمر عبر كوادرنا وإجراءاتنا وتقنياتنا.")),
            (("Safety", "السلامة"), ("Safety, reliability and efficiency in everything we do.", "السلامة والموثوقية والكفاءة في كل أعمالنا.")),
            (("Trust", "الثقة"), ("Long-term relationships built on trust, respect and integrity.", "علاقات طويلة الأمد قائمة على الثقة والاحترام والنزاهة."))]
    v = "".join(f'<div class="card"><div class="in"><h3>{L(lang, *a)}</h3><p>{L(lang, *b)}</p></div></div>' for a, b in vals)
    body = hero(lang, "team.jpg", L(lang, "About us", "من نحن"), L(lang, "A specialist contractor for the power and oil sectors", "مقاول متخصص لقطاعي الطاقة والنفط"),
                L(lang, "Iraqi electro-mechanical contractor, founded 2011, with a team track record since 2004.", "مقاول كهروميكانيكي عراقي، تأسس 2011، بخبرة فريق منذ 2004.")) + f"""
<section><div class="wrap grid2"><div><div class="kicker">{L(lang, "Our story", "قصتنا")}</div><h2>{L(lang, "Two specialist firms, one contractor", "شركتان متخصصتان، مقاول واحد")}</h2>
<p class="lead" style="margin-top:18px">{L(lang, "We are two partners, Omar Emad El Din and Saad Abdul-Jabbar. Each built and ran his own company for over a decade before uniting them as Technology World Co., combining rotating-equipment expertise with power and oil construction.", "نحن شريكان، عمر عماد الدين وسعد عبد الجبار. بنى وأدار كلٌّ منا شركته لأكثر من عشر سنوات قبل أن نوحّدهما في شركة عالم التكنلوجيا، فجمعنا خبرة المعدات الدوّارة مع إنشاءات الطاقة والنفط.")}</p>
<ul class="timeline">{t}</ul></div>
<figure><img src="/team.jpg" alt="{L(lang, 'Technology World site team', 'فريق عالم التكنلوجيا في الموقع')}" style="aspect-ratio:4/3"><figcaption>{L(lang, "Our site team on a substation project.", "فريق العمل في أحد مشاريع محطات التحويل.")}</figcaption></figure></div></section>
<section class="alt"><div class="wrap grid2"><div class="glasscard" style="background:#fff;border-color:var(--line)"><div class="kicker">{L(lang, "Vision", "الرؤية")}</div><p style="font-size:19px;margin:0">{L(lang, "To be the contractor of choice for power and oil projects in Iraq, and to help build the industries we serve.", "أن نكون الخيار الأول لمشاريع الطاقة والنفط في العراق، وأن نُسهم في تطوير القطاعات التي نعمل فيها.")}</p></div>
<div class="glasscard" style="background:#fff;border-color:var(--line)"><div class="kicker">{L(lang, "Mission", "الرسالة")}</div><p style="font-size:19px;margin:0">{L(lang, "To build, install and commission power and oil facilities safely, to specification and on schedule.", "إنشاء منشآت الطاقة والنفط ونصبها وتشغيلها تجريبياً وفق أعلى معايير السلامة والجودة، وفي المواعيد المحددة.")}</p></div></div>
<div class="wrap" style="margin-top:28px"><div class="grid4">{v}</div></div></section>
{cta(lang)}"""
    return L(lang, "About us", "من نحن"), L(lang, "History, vision and values of Technology World Co., an Iraqi electro-mechanical contractor founded in 2011.", "تاريخ ورؤية وقيم شركة عالم التكنلوجيا، مقاول كهروميكانيكي عراقي تأسس عام 2011."), body


def p_services(lang):
    cards = "".join(f'<div class="card"><img src="/{i}" alt="{html.escape(L(lang, *t))}" loading="lazy"><div class="in"><h3>{L(lang, *t)}</h3><p>{L(lang, *d)}</p></div></div>' for i, t, d in SVCS)
    sectors = L(lang, "Power generation · Substations & transmission · Refineries · Oil & gas field facilities · Water treatment · Industrial plants", "توليد الطاقة · محطات التحويل والنقل · المصافي · منشآت حقول النفط والغاز · معالجة المياه · المصانع")
    eq = [("eq-laser.jpg", ("Laser alignment", "المحاذاة بالليزر")), ("eq-pwht.jpg", ("Post-weld heat treatment", "المعالجة الحرارية بعد اللحام")), ("eq-magnetic.jpg", ("Magnetic particle testing", "الفحص بالجسيمات المغناطيسية")), ("eq-painting.jpg", ("Coating inspection", "فحص الطلاء"))]
    eqh = "".join(f'<figure><img src="/{i}" alt="{html.escape(L(lang, *t))}" loading="lazy" style="aspect-ratio:4/3"><figcaption>{L(lang, *t)}</figcaption></figure>' for i, t in eq)
    body = hero(lang, "eq-pumps.jpg", L(lang, "Services", "الخدمات"), L(lang, "From design to commissioning", "من التصميم إلى التسليم"),
                L(lang, "Engage us for a single scope or the full package: one contractor answers for design, supply, installation and commissioning.", "تعاقدوا معنا على جزء من الأعمال أو على المشروع كاملاً، ليتولى مقاول واحد مسؤولية التصميم والتجهيز والنصب والتشغيل التجريبي.")) + f"""
<section><div class="wrap"><div class="grid3">{cards}<div class="card" style="background:var(--navy);color:#DCE6F2;border:0"><div class="in"><h3 style="color:#fff">{L(lang, "Sectors we serve", "القطاعات التي نخدمها")}</h3><p style="color:#DCE6F2">{sectors}</p></div></div></div></div></section>
<section class="alt"><div class="wrap grid2"><div><div class="kicker">{L(lang, "Commissioning", "التشغيل")}</div><h2>{L(lang, "Our commissioning sequence", "مراحل التشغيل التجريبي")}</h2>
<ol style="margin:20px 0 0;padding-inline-start:22px;font-size:18px">{"".join(f"<li>{x}</li>" for x in [L(lang, "Pre-commissioning checks", "فحوصات ما قبل التشغيل"), L(lang, "Energisation & functional tests", "التغذية والاختبارات الوظيفية"), L(lang, "Performance testing", "اختبارات الأداء"), L(lang, "Commissioning support", "دعم التشغيل التجريبي"), L(lang, "Handover documentation", "وثائق التسليم")])}</ol></div>
<div><div class="kicker">{L(lang, "Rotating equipment", "المعدات الدوّارة")}</div><h2>{L(lang, "Our founding specialty", "تخصصنا منذ التأسيس")}</h2>
<p class="lead" style="margin-top:16px">{L(lang, "Precise alignment cuts vibration, bearing and seal wear, and unplanned downtime. We align to the vendor's tolerance table and record every stage: pipe-loose, pipe-tight, final cold and hot alignment.", "تحدّ المحاذاة الدقيقة من الاهتزاز وتآكل المحامل والحشوات والتوقفات غير المخطط لها. نحاذي وفق جدول الحدود المسموحة للمصنّع ونوثّق كل مرحلة: قبل ربط الأنابيب وبعده والمحاذاة النهائية على البارد والحار.")}</p></div></div></section>
<section><div class="wrap"><div class="kicker">{L(lang, "Equipment", "المعدات")}</div><h2>{L(lang, "The right equipment on every site", "المعدات المناسبة في كل موقع")}</h2>
<p class="lead" style="margin:16px 0 28px">{L(lang, "We hire the plant and specialist equipment each job needs directly from trusted suppliers, with valid inspection and calibration certificates.", "نستأجر المعدات الثقيلة والمتخصصة التي يحتاجها كل عمل مباشرة من موردين موثوقين، مع شهادات فحص ومعايرة سارية.")}</p>
<div class="grid4">{eqh}</div></div></section>
{cta(lang)}"""
    return L(lang, "Services", "الخدمات"), L(lang, "Engineering, procurement, construction, E&I installation, commissioning, rotating equipment alignment, maintenance and manpower supply in Iraq.", "الهندسة والتجهيز والإنشاء ونصب الأنظمة الكهربائية والتشغيل التجريبي ومحاذاة المعدات الدوّارة والصيانة وتجهيز الكوادر في العراق."), body


def p_projects(lang):
    btn = f'<button data-f="all" aria-pressed="true">{L(lang, "All", "الكل")}</button>' + "".join(f'<button data-f="{k}" aria-pressed="false">{L(lang, *v)}</button>' for k, v in SECT.items())
    rows = "".join(f'<tr data-s="{s}"><td class="img"><img src="/{im}" alt="{html.escape(L(lang, *n))}" loading="lazy"></td><td class="y"><span class="ltr">{y}</span></td><td>{L(lang, *n)}</td><td>{L(lang, *loc)}</td><td>{L(lang, *c)}</td><td><span class="tag t-{s}">{L(lang, *SECT[s])}</span></td></tr>' for y, n, loc, c, s, im in REG)
    gal = [("pr-compressor.jpg", ("Recycle (H₂) gas compressor packages ×4, Erbil Refinery", "حزم كابسات غاز التدوير (H₂) ×4، مصفى أربيل")), ("pr-khormala-ff.jpg", ("Firefighting PE network, Khormala Power Station", "شبكة إطفاء من البولي إثيلين، محطة كهرباء خورمالة")), ("pr-amine2.jpg", ("Amine Unit-2, Khormala Dome — construction, pre-commissioning & commissioning", "وحدة الأمين-2، قبة خورمالة — إنشاء وما قبل التشغيل والتشغيل"))]
    g = "".join(f'<figure><img src="/{i}" alt="{html.escape(L(lang, *t))}" loading="lazy" style="aspect-ratio:4/3"><figcaption>{L(lang, *t)}</figcaption></figure>' for i, t in gal)
    body = hero(lang, "pr-rumaila.jpg", L(lang, "Projects", "المشاريع"), L(lang, "21 projects since 2004", "21 مشروعاً منذ 2004"),
                L(lang, "Oil & gas, power, water and industrial projects across Iraq, from Basra to the Kurdistan Region.", "مشاريع نفط وغاز وطاقة ومياه وصناعة في عموم العراق، من البصرة إلى إقليم كوردستان.")) + f"""
<section><div class="wrap"><div class="kicker">{L(lang, "Project register", "سجل المشاريع")}</div><h2 style="margin-bottom:24px">{L(lang, "Project register, 2004–2024", "سجل المشاريع، 2004–2024")}</h2>
<div class="filters" role="group" aria-label="{L(lang, 'Filter by sector', 'تصفية حسب القطاع')}">{btn}</div>
<div class="table-wrap"><table class="reg proj"><thead><tr><th class="img"></th><th>{L(lang, "Year", "السنة")}</th><th>{L(lang, "Project / scope", "المشروع / نطاق العمل")}</th><th>{L(lang, "Location", "الموقع")}</th><th>{L(lang, "Client", "العميل")}</th><th>{L(lang, "Sector", "القطاع")}</th></tr></thead><tbody>{rows}</tbody></table></div>
<p style="font-size:14px;color:var(--muted);margin-top:12px">{L(lang, "Contract values and completion certificates are available on request. Projects before 2011 reflect the experience of our partners and team before the company was formed.", "قيم العقود وشهادات الإنجاز متوفرة عند الطلب. وتعكس المشاريع المنفّذة قبل عام 2011 خبرة الشركاء وكادر العمل قبل تأسيس الشركة.")}</p></div></section>
<section class="alt"><div class="wrap"><div class="kicker">{L(lang, "On site", "من المواقع")}</div><h2 style="margin-bottom:28px">{L(lang, "Construction highlights", "أبرز أعمال الإنشاء")}</h2><div class="grid3">{g}</div></div></section>
{cta(lang)}"""
    return L(lang, "Projects", "المشاريع"), L(lang, "Project register of Technology World Co.: refineries, gas power plants, 400/132 kV substations, water and industrial projects in Iraq.", "سجل مشاريع شركة عالم التكنلوجيا: مصافي ومحطات طاقة غازية ومحطات تحويل 400/132 ك.ف ومشاريع مياه وصناعة في العراق."), body


def p_hse(lang):
    hse = [L(lang, "HSE Management System Manual TW-HSE-MAN-001, aligned with ISO 45001 and ISO 14001", "دليل نظام إدارة السلامة TW-HSE-MAN-001، متوافق مع ISO 45001 وISO 14001"),
           L(lang, "Risk assessment and Job Safety Analysis before every task", "تقييم المخاطر وتحليل سلامة العمل قبل كل مهمة"),
           L(lang, "Permit to work for hot work, heights, confined space, electrical, lifting, excavation and H2S", "تصاريح العمل للأعمال الساخنة والمرتفعات والأماكن المحصورة والكهرباء والرفع والحفر وغاز H2S"),
           L(lang, "Lock-out / tag-out for electrical and rotating equipment", "العزل والإقفال للكهرباء والمعدات الدوّارة"),
           L(lang, "Stop Work Authority for every worker", "صلاحية إيقاف العمل لكل عامل"),
           L(lang, "An HSE officer on every project, reporting directly to the Managing Director", "مسؤول سلامة لكل مشروع يرتبط مباشرةً بالمدير المفوض"),
           L(lang, "Daily toolbox talks, weekly inspections, incident reporting and investigation", "حديث سلامة يومي وفحوصات أسبوعية والإبلاغ عن الحوادث والتحقيق فيها")]
    qa = [L(lang, "QA/QC Manual TW-QA-MAN-001", "دليل ضبط وتأكيد الجودة TW-QA-MAN-001"), L(lang, "Inspection and test plan agreed with the client for every scope", "خطة فحص واختبار متفق عليها مع العميل لكل نطاق عمل"),
          L(lang, "A QC inspector assigned to every project", "مفتش جودة مكلَّف لكل مشروع"), L(lang, "Alignment, electrical test and weld inspection records", "سجلات المحاذاة والفحوصات الكهربائية وفحص اللحام"),
          L(lang, "Calibrated test equipment with valid certificates", "أجهزة فحص معايَرة بشهادات سارية"), L(lang, "Complete handover dossiers", "ملفات تسليم كاملة")]
    tg = [("0", L(lang, "fatalities target", "هدف الوفيات")), ("0", L(lang, "lost-time injuries target", "هدف الإصابات المضيّعة للوقت")), ("100%", L(lang, "tasks with RA/JSA before start", "من المهام بتقييم مخاطر مسبق"))]
    tgh = "".join(f'<div class="card"><div class="in"><strong class="ltr" style="font-family:Archivo,sans-serif;font-size:40px;color:var(--navy)">{a}</strong><p>{b}</p></div></div>' for a, b in tg)
    body = hero(lang, "eq-sandblast.jpg", L(lang, "HSE & Quality", "السلامة والجودة"), L(lang, "Safety and quality, written down and used", "السلامة والجودة مكتوبة ومطبّقة"),
                L(lang, "Our systems are documented, applied on every site, and available for client review.", "أنظمتنا موثّقة ومطبّقة في كل موقع ومتاحة لمراجعة العميل.")) + f"""
<section><div class="wrap"><div class="quote">{L(lang, "All incidents are preventable. No job is so urgent that it cannot be done safely.", "جميع الحوادث يمكن منعها، ولا يوجد عمل عاجل إلى حدٍّ يبرّر تنفيذه دون أمان.")}</div>
<div class="grid2" style="margin-top:44px"><div><h2 style="font-size:32px;margin-bottom:18px">{L(lang, "Health, safety & environment", "الصحة والسلامة والبيئة")}</h2>{li(hse)}</div>
<div><h2 style="font-size:32px;margin-bottom:18px">{L(lang, "Quality", "الجودة")}</h2>{li(qa)}</div></div></div></section>
<section class="alt"><div class="wrap"><div class="kicker">{L(lang, "Our targets", "أهدافنا")}</div><div class="grid3">{tgh}</div>
<p style="margin-top:20px;color:var(--muted)">{L(lang, "HSE policy, quality policy and manuals are part of our prequalification file and provided on request.", "سياسة السلامة وسياسة الجودة والأدلة جزء من ملف التأهيل المسبق وتُقدَّم عند الطلب.")}</p></div></section>
{cta(lang)}"""
    return L(lang, "HSE & Quality", "السلامة والجودة"), L(lang, "HSE management system, permit to work, risk assessment and QA/QC at Technology World Co.", "نظام إدارة السلامة وتصاريح العمل وتقييم المخاطر وضبط الجودة في شركة عالم التكنلوجيا."), body


def p_cert(lang):
    rows = [(L(lang, "Company registration — Kurdistan Region", "تسجيل الشركة — إقليم كوردستان"), L(lang, "Ministry of Trade and Industry, KRG — Reg. No. 12296, 10 Feb 2011 · private limited company, capital IQD 150,000,000", "وزارة التجارة والصناعة، حكومة الإقليم — رقم التسجيل 12296 بتاريخ 10/2/2011 · شركة خاصة محدودة برأس مال 150,000,000 دينار"), "ok", L(lang, "Registered", "مسجّلة")),
            (L(lang, "Contractor classification", "تصنيف المقاولين"), L(lang, "Grade 3 — Electrical & Mechanical works", "الدرجة الثالثة — الأعمال الكهربائية والميكانيكية"), "ok", L(lang, "Classified", "مصنّفة")),
            (L(lang, "Kurdistan Contractors Union — Erbil", "اتحاد مقاولي كوردستان — فرع أربيل"), L(lang, "Member No. 1467", "عضوية رقم 1467"), "ok", L(lang, "Member", "عضو")),
            (L(lang, "Companies income tax — Erbil", "ضريبة دخل الشركات — أربيل"), L(lang, "Companies Income Tax Directorate, Erbil — Tax file No. 4713", "مديرية ضريبة دخل الشركات، أربيل — الإضبارة الضريبية رقم 4713"), "ok", L(lang, "Registered", "مسجّلة")),
            (L(lang, "Legal adviser", "المستشار القانوني"), L(lang, "Appointed through the Kurdistan Bar Association", "معيّن عبر نقابة محامي كوردستان"), "ok", L(lang, "Appointed", "معيّن")),
            (L(lang, "Registered vendor", "مورّد مسجّل"), L(lang, "KAR Group", "مجموعة كار"), "ok", L(lang, "Active", "فعّال")),
            (L(lang, "Avetta supplier prequalification", "التأهيل المسبق في Avetta"), L(lang, "Oil & gas operators", "شركات النفط والغاز"), "prog", L(lang, "In progress", "قيد الإنجاز")),
            (L(lang, "HSE Management System", "نظام إدارة السلامة"), "TW-HSE-MAN-001 Rev.0", "ok", L(lang, "In place", "مطبّق")),
            (L(lang, "QA/QC Management System", "نظام إدارة الجودة"), "TW-QA-MAN-001 Rev.0", "ok", L(lang, "In place", "مطبّق")),
            ("ISO 9001 / 14001 / 45001", L(lang, "Quality, environment, OH&S", "الجودة، البيئة، الصحة والسلامة المهنية"), "plan", L(lang, "Planned", "مخطط له"))]
    tr = "".join(f'<tr><td><b style="color:var(--navy)">{a}</b></td><td>{b}</td><td><span class="status s-{s}">{t}</span></td></tr>' for a, b, s, t in rows)
    letters = [("KAR Group", L(lang, "Good-performance letter C041, Khormala Amine-2 (2020)", "كتاب تأييد حسن أداء C041، أمين-2 خورمالة (2020)")),
               ("Ventech Engineering", L(lang, "Reference letter, Erbil Refinery and Khormala (2014)", "رسالة تزكية، مصفى أربيل وخورمالة (2014)")),
               ("GE Energy Services", L(lang, "Recognition, 4 × GE 9001E gas turbines, Erbil Gas Power Station (2008)", "شهادة تقدير، 4 توربينات GE 9001E، محطة أربيل الغازية (2008)")),
               ("ABB", L(lang, "Certificate, GE Frame 9E gas turbine installation (2007)", "شهادة، تنصيب توربينات GE Frame 9E (2007)")),
               ("InterEnergoServis", L(lang, "Reference, Dora and South Baghdad power stations (2004)", "رسالة تزكية، محطتا الدورة وجنوب بغداد (2004)"))]
    lh = "".join(f'<div class="card"><div class="in"><h3>{a}</h3><p>{b}</p></div></div>' for a, b in letters)
    body = hero(lang, "pr-erbilref12.jpg", L(lang, "Certifications", "التسجيلات"), L(lang, "Registrations and recognition", "التسجيلات والتزكيات"),
                L(lang, "Certified copies of every document are included in our prequalification file.", "نسخ مصدّقة من كل وثيقة مرفقة بملف التأهيل المسبق.")) + f"""
<section><div class="wrap"><div class="table-wrap"><table class="reg"><thead><tr><th>{L(lang, "Document", "الوثيقة")}</th><th>{L(lang, "Issued by / detail", "الجهة / التفاصيل")}</th><th>{L(lang, "Status", "الحالة")}</th></tr></thead><tbody>{tr}</tbody></table></div></div></section>
<section class="alt"><div class="wrap"><div class="kicker">{L(lang, "Recognition", "التزكيات")}</div><h2 style="margin-bottom:28px">{L(lang, "Reference letters on file", "رسائل تزكية موثّقة")}</h2><div class="grid3">{lh}</div></div></section>
<section><div class="wrap"><div class="kicker">{L(lang, "Downloads", "التحميلات")}</div><div class="grid3">
<a class="dl" href="/assets/docs/TW_Company_Profile_EN.pdf" download><span class="ic">PDF</span><span><b>Company Profile (English)</b><small>20 pages</small></span></a>
<a class="dl" href="/assets/docs/TW_Company_Profile_AR.pdf" download><span class="ic">PDF</span><span><b>الملف التعريفي (عربي)</b><small>20 صفحة</small></span></a>
<a class="dl" href="/assets/docs/TW_Capability_Statement.pdf" download><span class="ic">PDF</span><span><b>Capability Statement</b><small>1 page</small></span></a></div></div></section>
{cta(lang)}"""
    return L(lang, "Certifications", "التسجيلات"), L(lang, "Registrations, vendor status, management systems and reference letters of Technology World Co.", "التسجيلات وحالة المورّد وأنظمة الإدارة ورسائل التزكية لشركة عالم التكنلوجيا."), body


def p_team(lang):
    disc = [L(lang, *x) for x in [("Mechanical", "الميكانيك"), ("Electrical", "الكهرباء"), ("Instrumentation", "الآلات الدقيقة"), ("Civil", "المدني"), ("Commissioning", "التشغيل"), ("Protection systems", "أنظمة الحماية"), ("Cathodic protection", "الحماية الكاثودية"), ("DCS", "DCS"), ("Planning", "التخطيط"), ("Skilled technicians", "فنيون مهرة")]]
    body = hero(lang, "team.jpg", L(lang, "Team", "فريقنا"), L(lang, "Who runs the work", "من يدير العمل"),
                L(lang, "A flat structure, so decisions on site are made quickly and HSE has a direct line to the top.", "هيكل إداري مختصر يسرّع اتخاذ القرار في الموقع، ويمنح السلامة ارتباطاً مباشراً بالإدارة العليا.")) + f"""
<section><div class="wrap"><div class="org">
<div class="b top">{L(lang, "Managing Director", "المدير المفوض")}</div><div class="v"></div><div class="h" style="width:min(300px,60%)"></div>
<div class="row"><div><div class="v"></div><div class="b mid">{L(lang, "Deputy Managing Director", "معاون المدير")}</div></div><div><div class="v"></div><div class="b mid">{L(lang, "E&I Manager", "مدير الكهرباء والآلات الدقيقة")}</div></div></div>
<div class="v"></div><div class="h"></div>
<div class="row"><div><div class="v"></div><div class="b">{L(lang, "Technical / site managers", "المدراء الفنيون ومدراء المواقع")}</div></div><div><div class="v"></div><div class="b hse">{L(lang, "HSE Officer (per project)", "مسؤول السلامة (لكل مشروع)")}</div></div><div><div class="v"></div><div class="b">{L(lang, "QC Inspector (per project)", "مفتش الجودة (لكل مشروع)")}</div></div><div><div class="v"></div><div class="b">{L(lang, "Planning & administration", "التخطيط والإدارة")}</div></div></div>
</div></div></section>
<section class="alt"><div class="wrap"><div class="kicker">{L(lang, "Disciplines", "الاختصاصات")}</div><h2 style="margin-bottom:20px">{L(lang, "Engineering and site teams", "فرق الهندسة والمواقع")}</h2>
<p style="font-size:19px">{" · ".join(disc)}</p><p class="lead">{L(lang, "Site teams scale up with skilled technicians and specialist crews for each project.", "يُعزَّز فريق الموقع بفنيين مهرة وفرق متخصصة وفق متطلبات كل مشروع.")}</p></div></section>
{cta(lang)}"""
    return L(lang, "Team", "فريقنا"), L(lang, "Organisation and engineering disciplines of Technology World Co.", "الهيكل التنظيمي والاختصاصات الهندسية لشركة عالم التكنلوجيا."), body


def p_careers(lang):
    roles = [L(lang, *x) for x in [("Mechanical and rotating-equipment engineers", "مهندسو ميكانيك ومعدات دوّارة"), ("Electrical and instrumentation engineers and technicians", "مهندسو وفنيو كهرباء وآلات دقيقة"),
             ("Commissioning engineers", "مهندسو تشغيل"), ("HSE officers (NEBOSH / IOSH)", "مسؤولو سلامة (NEBOSH / IOSH)"), ("QC inspectors", "مفتشو جودة"), ("Fitters, welders, electricians and riggers", "فنيو تركيب ولحام وكهرباء ورفع")]]
    subj = "Job%20application%20-%20Technology%20World"
    body = hero(lang, "svc-manpower.jpg", L(lang, "Careers", "الوظائف"), L(lang, "Build Iraq's power and oil plants with us", "ابنِ معنا محطات الطاقة والنفط في العراق"),
                L(lang, "We hire engineers, supervisors and skilled crews for projects across Iraq.", "نوظّف مهندسين ومشرفين وفرقاً ماهرة لمشاريع في عموم العراق.")) + f"""
<section><div class="wrap grid2"><div><div class="kicker">{L(lang, "Who we look for", "من نبحث عنهم")}</div><h2 style="margin-bottom:18px">{L(lang, "Roles we recruit for", "الوظائف التي نوظّف لها")}</h2>{li(roles)}</div>
<div class="card"><div class="in"><h3>{L(lang, "How to apply", "طريقة التقديم")}</h3>
<p>{L(lang, "Send your CV with your trade, years of experience, certificates and the city you are based in. We keep every CV on file and contact you when a matching project starts.", "أرسل سيرتك الذاتية مع اختصاصك وسنوات الخبرة والشهادات والمدينة التي تسكن بها. نحتفظ بكل سيرة ذاتية ونتواصل معك عند بدء مشروع مناسب.")}</p>
<p style="margin-top:16px"><a class="btn red" href="mailto:{EMAIL}?subject={subj}">{L(lang, "Email your CV", "أرسل سيرتك الذاتية")}</a></p>
<p style="margin-top:12px">{L(lang, "We are an equal-opportunity employer. Safety training is provided before site work.", "نوفّر فرصاً متكافئة للجميع، وتدريب سلامة قبل العمل في الموقع.")}</p></div></div></div></section>
{cta(lang)}"""
    return L(lang, "Careers", "الوظائف"), L(lang, "Jobs for engineers, technicians, HSE officers and skilled crews at Technology World Co. in Iraq.", "وظائف للمهندسين والفنيين ومسؤولي السلامة والفرق الماهرة في شركة عالم التكنلوجيا في العراق."), body


def p_contact(lang):
    body = hero(lang, "hero.jpg", L(lang, "Contact", "تواصل معنا"), L(lang, "Let's talk about your project", "لنتحدث عن مشروعك"),
                L(lang, "Call or email us to discuss scope, request a quotation, or ask for our full prequalification documents.", "اتصل بنا أو راسلنا لمناقشة نطاق العمل، أو طلب عرض سعر، أو طلب ملف التأهيل المسبق الكامل.")) + f"""
<section><div class="wrap grid2"><div><ul class="contact-list">
<li><small>{L(lang, "Phone", "الهاتف")}</small><a href="tel:+9647703993247" class="ltr">{PHONE_SAAD}</a><br><a href="tel:+9647706920939" class="ltr">{PHONE_YAZEN}</a></li>
<li><small>{L(lang, "Email", "البريد الإلكتروني")}</small><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><small>{L(lang, "Head office", "المقر الرئيسي")}</small><span>{L(lang, "MRF 4 Towers, Erbil, Kurdistan Region, Iraq", "أبراج MRF 4، أربيل، إقليم كوردستان، العراق")}</span></li>
<li><small>LinkedIn</small><a href="{LI}" rel="noopener" dir="ltr">Technology World Co.</a></li></ul>
<p style="margin-top:20px"><a class="btn line" href="https://wa.me/9647706920939">{L(lang, "Message us on WhatsApp", "راسلنا على واتساب")}</a></p></div>
<form class="enq" id="enq"><h2 style="font-size:28px">{L(lang, "Send an enquiry", "أرسل استفساراً")}</h2>
<label>{L(lang, "Name", "الاسم")}<input name="n" required autocomplete="name"></label>
<label>{L(lang, "Company", "الشركة")}<input name="c" autocomplete="organization"></label>
<label>{L(lang, "Email or phone", "البريد أو الهاتف")}<input name="e" required></label>
<label>{L(lang, "Message", "الرسالة")}<textarea name="m" rows="5" required></textarea></label>
<button class="btn red" type="submit" style="border:0;cursor:pointer;justify-self:start">{L(lang, "Send", "إرسال")}</button>
<small style="color:var(--muted)">{L(lang, "This opens your email app with the message ready to send.", "يفتح هذا تطبيق البريد لديك والرسالة جاهزة للإرسال.")}</small></form></div></section>
<script>document.getElementById('enq').addEventListener('submit',e=>{{e.preventDefault();const f=e.target;
const b=`Name: ${{f.n.value}}\\nCompany: ${{f.c.value}}\\nContact: ${{f.e.value}}\\n\\n${{f.m.value}}`;
location.href='mailto:{EMAIL}?subject='+encodeURIComponent('Website enquiry - '+f.n.value)+'&body='+encodeURIComponent(b);}});</script>"""
    return L(lang, "Contact", "تواصل معنا"), L(lang, "Contact Technology World Co. in Erbil: phone, email, LinkedIn and enquiry form.", "تواصل مع شركة عالم التكنلوجيا في أربيل: الهاتف والبريد ولينكدإن ونموذج الاستفسار."), body


FUN = dict(index=p_index, about=p_about, services=p_services, projects=p_projects, hse=p_hse, certifications=p_cert, team=p_team, careers=p_careers, contact=p_contact)
open(os.path.join(ROOT, "assets/site.css"), "w").write(CSS.strip())
os.makedirs(os.path.join(ROOT, "ar"), exist_ok=True)
sm = []
for lang in ["en", "ar"]:
    for p in PAGES:
        title, desc, body = FUN[p](lang)
        out = os.path.join(ROOT, ("ar/" if lang == "ar" else "") + ("index.html" if p == "index" else p + ".html"))
        open(out, "w").write(shell(lang, p, title, desc, body))
        sm.append("https://www.tworld.cc" + url(lang, p))
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in sm) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nAllow: /\nSitemap: https://www.tworld.cc/sitemap.xml\n")
print("built", len(sm), "pages")
