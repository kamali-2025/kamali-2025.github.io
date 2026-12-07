import datetime
import json
import os

# 1. Customize your personal profile & abilities here
PROFILE = {
    "name": "Dr. Alireza Kamali Dehkordi",
    "alternate_name": "Alireza Kamali",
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
        "Computational Genetics & 3D Protein Folding Simulation",
        "Multilingual Speech Recognition & NLP Translation Systems",
        "Flask Web Applications & HTTPS Security",
        "Orbital Mechanics & Scientific Data Visualization",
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

# 2. Build Google Schema.org JSON-LD structured data
schema_data = {
    "@context": "https://schema.org",
    "@type": "Person",
    "name": PROFILE["name"],
    "alternateName": PROFILE["alternate_name"],
    "jobTitle": PROFILE["job_title"],
    "description": PROFILE["summary"],
    "url": BASE_URL,
    "address": {"@type": "PostalAddress", "addressLocality": "Lake Butler", "addressRegion": "FL", "addressCountry": "US"},
    "knowsAbout": PROFILE["abilities"],
    "sameAs": [
        "https://soundcloud.com/dr-kamali1960",
        "https://payhip.com/geneticscience",
        f"https://github.com/{PROFILE['github_user']}",
        *[f"https://github.com/{PROFILE['github_user']}/{p['repo']}" for p in PROFILE["projects"]],
    ],
}

skills_html = "\n".join(f"        <li>{skill}</li>" for skill in PROFILE["abilities"])
projects_html = "\n".join(
    f"""      <div class="card">
        <h3><a href="https://github.com/{PROFILE['github_user']}/{p['repo']}" target="_blank">{p['title']}</a></h3>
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
{json.dumps(schema_data, indent=2)}
  </script>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; background: #0d1117; color: #e6edf3; max-width: 860px; margin: 0 auto; padding: 2rem 1.2rem; line-height: 1.6; }}
    h1 {{ color: #58a6ff; margin-bottom: 0.2rem; }}
    .subtitle {{ color: #3fb950; font-weight: 600; margin-top: 0; }}
    h2 {{ border-bottom: 1px solid #30363d; padding-bottom: 0.4rem; margin-top: 2rem; color: #f0f6fc; }}
    ul {{ columns: 2; gap: 1.5rem; padding-left: 1.2rem; }}
    .card {{ background: #161b22; border: 1px solid #30363d; border-radius: 10px; padding: 1rem 1.2rem; margin-bottom: 1rem; }}
    .card h3 {{ margin: 0 0 0.4rem 0; }}
    a {{ color: #58a6ff; text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
  </style>
</head>
<body>
  <header>
    <h1>{PROFILE['name']}</h1>
    <p class="subtitle">{PROFILE['job_title']} • {PROFILE['location']}</p>
    <p>{PROFILE['summary']}</p>
    <p><a href="https://github.com/{PROFILE['github_user']}" target="_blank">GitHub Profile (@{PROFILE['github_user']})</a></p>
  </header>

  <section>
    <h2>Core Abilities &amp; Technical Expertise</h2>
    <ul>
{skills_html}
    </ul>
  </section>

  <section>
    <h2>Publications &amp; Digital Bookstore</h2>
    <div class="card">
      <h3><a href="https://payhip.com/geneticscience" target="_blank">Genetic Science Ebook Store (Payhip)</a></h3>
      <p>Illustrated computational genetics, molecular biology, and evolutionary science publications by Dr. Alireza Kamali Dehkordi.</p>
    <div class="card">
      <h3><a href="https://soundcloud.com/dr-kamali1960" target="_blank">SoundCloud Audio &amp; Music Profile (@dr-kamali1960)</a></h3>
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
<urlset xmlns="http://sitemaps.org">
  <url>
    <loc>{BASE_URL}/</loc>
    <lastmod>{today}</lastmod>
    <priority>1.0</priority>
  </url>
</urlset>
"""

robots = f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n"

open("index.html", "w", encoding="utf-8").write(html)
open("sitemap.xml", "w", encoding="utf-8").write(sitemap)
open("robots.txt", "w", encoding="utf-8").write(robots)
print("SUCCESS! Generated index.html, sitemap.xml, and robots.txt for:", BASE_URL)
