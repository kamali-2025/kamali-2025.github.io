import datetime
import json
import os

# 1. Customize your personal profile, abilities, projects & videos here
PROFILE = {
    "name": "Dr. Alireza Kamali Dehkordi",
    "alternate_name": ["Alireza Kamali", "دکتر علیرضا کمالی دهکردی"],
    "job_title": "Cybersecurity Analyst, Computational Biologist & Python Developer",
    "location": "Lake Butler, Florida, USA",
    "github_user": "kamali-2025",
    "summary": (
        "Python software developer, CompTIA Security+ (SY0-701) practitioner, and computational "
        "genetics researcher building SOC threat-detection tools, real-time multilingual voice "
        "translators, and 3D molecular evolution simulations."
    ),
    "abilities": [
        "Python Software Engineering",
        "Cybersecurity & SOC Log Analysis (CompTIA Security+ SY0-701)",
        "Endpoint Threat Detection & Antivirus Architecture",
        "Molecular Immunology & Immunochemistry",
        "Monoclonal & Recombinant Antibody Engineering",
        "Computational Genetics & 3D Protein Folding Simulation",
        "Multilingual Speech Recognition & NLP Translation Systems",
        "Flask Web Applications & HTTPS Security",
        "Orbital Mechanics & Scientific Data Visualization",
    ],
    "videos": [
        {
            "id": "KNwzqiiSH9s",
            "title": "Pond & Fresh Water Bacteria",
            "desc": "Microbiology short science clip observing pond and freshwater bacteria by Dr. Alireza Kamali Dehkordi.",
            "upload_date": "2026-12-07T00:00:00+00:00",
            "duration": "PT1M",
            "language": ["en"],
        },
    ],
    "projects": [
        {
            "title": "Kamali Two-Way Voice Translator",
            "repo": "kamali-voice-translator",
            "desc": "Real-time bidirectional voice & text translator supporting Farsi, English, German, and Spanish on Windows and iOS.",
        },
        {
            "title": "Bio-Evolution Studio (3D Protein Folding)",
            "repo": "kamali-protein-evolution",
            "desc": "Computational genetics suite modeling DNA unzipping, mRNA transcription, 3D enzyme active-site evolution, and speciation.",
        },
        {
            "title": "Kamali Antivirus Guard (Cyber-SOC Console)",
            "repo": "kamali-antivirus-guard",
            "desc": "Endpoint security monitor, heuristic scanner, and incident response dashboard built in Python.",
        },
        {
            "title": "Satellite Orbit Simulator",
            "repo": "kamali-satellite-orbit",
            "desc": "Physics-driven orbital mechanics trajectory and telemetry visualization engine.",
        },
    ],
}

BASE_URL = f"https://{PROFILE['github_user']}.github.io"
PERSON_ID = f"{BASE_URL}/#person"

# 2. Build Google Schema.org JSON-LD @graph (Person + VideoObject nodes)
person_node = {
    "@type": "Person",
    "@id": PERSON_ID,
    "name": PROFILE["name"],
    "alternateName": PROFILE["alternate_name"],
    "jobTitle": PROFILE["job_title"],
    "description": PROFILE["summary"],
    "url": f"{BASE_URL}/",
    "address": {
        "@type": "PostalAddress",
        "addressLocality": "Lake Butler",
        "addressRegion": "FL",
        "addressCountry": "US",
    },
    "knowsAbout": PROFILE["abilities"],
    "sameAs": [
        "https://soundcloud.com/dr-kamali1960",
        "https://payhip.com/geneticscience",
        f"https://github.com/{PROFILE['github_user']}",
        *[f"https://github.com/{PROFILE['github_user']}/{p['repo']}" for p in PROFILE["projects"]],
    ],
}

video_nodes = [
    {
        "@type": "VideoObject",
        "@id": f"{BASE_URL}/#video-{idx}",
        "name": v["title"],
        "description": v["desc"],
        "thumbnailUrl": [f"https://img.youtube.com/vi/{v['id']}/maxresdefault.jpg"],
        "uploadDate": v["upload_date"],
        "duration": v["duration"],
        "embedUrl": f"https://www.youtube.com/embed/{v['id']}",
        "contentUrl": f"https://www.youtube.com/watch?v={v['id']}",
        "inLanguage": v["language"],
        "author": {"@id": PERSON_ID},
    }
    for idx, v in enumerate(PROFILE["videos"], start=1)
]

schema_data = {
    "@context": "https://schema.org",
    "@graph": [person_node, *video_nodes],
}

skills_html = "\n".join(f"        <li>{skill}</li>" for skill in PROFILE["abilities"])

videos_html = "\n".join(
    f"""      <article class="card video-card">
        <div class="video-wrapper">
          <iframe
            src="https://www.youtube.com/embed/{v['id']}"
            title="{v['title']}"
            loading="lazy"
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
            referrerpolicy="strict-origin-when-cross-origin"
            allowfullscreen>
          </iframe>
        </div>
        <h3><a href="https://www.youtube.com/watch?v={v['id']}" target="_blank" rel="noopener">{v['title']}</a></h3>
        <p>{v['desc']}</p>
      </article>"""
    for v in PROFILE["videos"]
)

projects_html = "\n".join(
    f"""      <div class="card">
        <h3><a href="https://github.com/{PROFILE['github_user']}/{p['repo']}" target="_blank" rel="noopener">{p['title']}</a></h3>
        <p>{p['desc']}</p>
      </div>"""
    for p in PROFILE["projects"]
)

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{PROFILE['name']} — {PROFILE['job_title']}</title>
  <meta name="description" content="{PROFILE['summary']}" />
  <meta name="keywords" content="{PROFILE['name']}, Python Developer, Cybersecurity, CompTIA Security+, Computational Biology, {PROFILE['github_user']}" />
  <link rel="canonical" href="{BASE_URL}/" />
  <script type="application/ld+json">
{json.dumps(schema_data, indent=2, ensure_ascii=False)}
  </script>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; background: #0d1117; color: #e6edf3; max-width: 860px; margin: 0 auto; padding: 2rem 1.2rem; line-height: 1.6; }}
    h1 {{ color: #58a6ff; margin-bottom: 0.2rem; }}
    .subtitle {{ color: #3fb950; font-weight: 600; margin-top: 0; }}
    h2 {{ border-bottom: 1px solid #30363d; padding-bottom: 0.4rem; margin-top: 2rem; color: #f0f6fc; }}
    ul {{ columns: 2; gap: 1.5rem; padding-left: 1.2rem; }}
    .card {{ background: #161b22; border: 1px solid #30363d; border-radius: 10px; padding: 1rem 1.2rem; margin-bottom: 1rem; }}
    .card h3 {{ margin: 0 0 0.4rem 0; }}
    .video-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1rem; }}
    .video-card {{ margin-bottom: 0; }}
    .video-wrapper {{ position: relative; width: 100%; padding-bottom: 56.25%; height: 0; overflow: hidden; border-radius: 8px; margin-bottom: 0.8rem; background: #010409; }}
    .video-wrapper iframe {{ position: absolute; top: 0; left: 0; width: 100%; height: 100%; border: 0; }}
    a {{ color: #58a6ff; text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
  </style>
</head>
<body>
  <header>
    <h1>{PROFILE['name']}</h1>
    <p class="subtitle">{PROFILE['job_title']} • {PROFILE['location']}</p>
    <p>{PROFILE['summary']}</p>
    <p><a href="https://github.com/{PROFILE['github_user']}" target="_blank" rel="noopener">GitHub Profile (@{PROFILE['github_user']})</a></p>
  </header>

  <section dir="rtl" lang="fa" style="background:#161b22; border:1px solid #30363d; border-radius:10px; padding:1.2rem 1.4rem; margin-top:2rem; text-align:right; font-family:Tahoma, Vazirmatn, sans-serif; line-height:1.9;">
    <h2 style="border-bottom:1px solid #30363d; padding-bottom:0.4rem; margin-top:0; color:#58a6ff;">درباره دکتر علیرضا کمالی دهکردی (ایمنی‌شناسی مولکولی و ایمنوشیمی)</h2>
    <p>دکتر علیرضا کمالی دهکردی پژوهشگر حوزه ایمنی‌شناسی مولکولی و ایمنوشیمی است که تمرکز علمی وی بر زیست‌فناوری نوین، مهندسی آنتی‌بادی و توسعه فرآورده‌های زیستی درمانی قرار دارد. زمینه‌های اصلی فعالیت علمی ایشان شامل بررسی ساختاری و عملکردی برهم‌کنش‌های آنتی‌ژن–آنتی‌بادی، طراحی و بهینه‌سازی آنتی‌بادی‌های مونوکلونال و نوترکیب، ارزیابی ایمنی‌زایی فرآورده‌های زیستی و به‌کارگیری روش‌های ایمنوشیمی در پزشکی دقیق و ایمنی‌درمانی سرطان است.</p>
    <p style="margin-bottom:0;">فعالیت‌های پژوهشی ایشان با رویکردی میان‌رشته‌ای و مبتنی بر شواهد علمی، بر پیوند میان مبانی مولکولی ایمنی‌شناسی، فناوری‌های پیشرفته تشخیصی و توسعه درمان‌های هدفمند متمرکز است. در آثار علمی و آموزشی ایشان، تلاش برای ارائه چارچوبی نظام‌مند با هدف انتقال دانش پایه به حوزه‌های کاربردی بالینی و صنعتی در علوم پزشکی و زیست‌فناوری مشهود است. این رویکرد بر تقویت ارتباط میان پژوهش‌های بنیادی، توسعه فناوری‌های نوین و کاربردهای عملی آن‌ها در تشخیص، پیشگیری و درمان بیماری‌ها تأکید دارد.</p>
  </section>

  <section>
    <h2>Core Abilities &amp; Technical Expertise</h2>
    <ul>
{skills_html}
    </ul>
  </section>

  <section id="science-videos">
    <h2>Science &amp; Microbiology Videos</h2>
    <div class="video-grid">
{videos_html}
    </div>
  </section>

  <section>
    <h2>Publications &amp; Digital Bookstore</h2>
    <div class="card">
      <h3><a href="https://payhip.com/geneticscience" target="_blank" rel="noopener">Genetic Science Ebook Store (Payhip)</a></h3>
      <p>Illustrated computational genetics, molecular biology, and evolutionary science publications by Dr. Alireza Kamali Dehkordi.</p>
    </div>
    <div class="card">
      <h3><a href="https://soundcloud.com/dr-kamali1960" target="_blank" rel="noopener">SoundCloud Audio &amp; Music Profile (@dr-kamali1960)</a></h3>
      <p>Original audio recordings, lectures, and music productions by Dr. Alireza Kamali Dehkordi.</p>
    </div>
  </section>

  <section>
    <h2>Featured Open-Source Python Projects</h2>
{projects_html}
  </section>
</body>
</html>
"""

today = datetime.date.today().isoformat()
sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{BASE_URL}/</loc>
    <lastmod>{today}</lastmod>
    <priority>1.0</priority>
  </url>
</urlset>
"""

robots = f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n"

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sitemap)
with open("robots.txt", "w", encoding="utf-8") as f:
    f.write(robots)

print("SUCCESS! Updated index.html, sitemap.xml, and robots.txt with Science Videos & VideoObject schema.")
