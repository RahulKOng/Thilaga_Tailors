from pathlib import Path
import re
import shutil
from datetime import datetime

root = Path(__file__).resolve().parent
index = root / "index.html"
if not index.exists():
    raise SystemExit("Put this script beside your repository's index.html.")

html = index.read_text(encoding="utf-8")
original = html

html, n = re.subn(
    r'<meta name="description"\s+content="[^"]*"\s*>',
    '''<meta name="description" content="Thilaga Tailor Shop in Namakkal offers bridal blouse designing, Aari and embroidery work, custom saree blouse stitching, salwar and suit tailoring. Established in 1994. Call or WhatsApp +91 97513 99178.">
    <link rel="canonical" href="https://thilagatailor.in/">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <meta name="theme-color" content="#800000">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Thilaga Tailor Shop">
    <meta property="og:title" content="Thilaga Tailor Shop | Ladies Tailoring in Namakkal">
    <meta property="og:description" content="Bridal blouse designing, custom saree blouse stitching and women's tailoring in Namakkal. Established in 1994.">
    <meta property="og:url" content="https://thilagatailor.in/">
    <meta property="og:image" content="https://thilagatailor.in/logo.png">
    <meta name="twitter:card" content="summary">
    <meta name="twitter:title" content="Thilaga Tailor Shop | Ladies Tailoring in Namakkal">
    <meta name="twitter:description" content="Bridal blouse designing, custom saree blouse stitching and women's tailoring in Namakkal.">''',
    html, count=1, flags=re.I
)
if n != 1:
    raise SystemExit("Could not find the existing meta description; no changes saved.")

html, n = re.subn(
    r'"telephone"\s*:\s*"\+91-9751399178"\s*,\s*"address"\s*:\s*\{\s*"@type"\s*:\s*"PostalAddress"\s*,\s*"streetAddress"\s*:\s*"[^"]*"\s*,\s*"addressLocality"\s*:\s*"Namakkal"\s*,\s*"addressRegion"\s*:\s*"TN"\s*,\s*"postalCode"\s*:\s*"637001"\s*,\s*"addressCountry"\s*:\s*"IN"\s*\}',
    '''"@id": "https://thilagatailor.in/#business",
      "url": "https://thilagatailor.in/",
      "image": "https://thilagatailor.in/logo.png",
      "telephone": "+91-97513-99178",
      "description": "Thilaga Tailor Shop is a ladies tailoring business in Namakkal, Tamil Nadu, offering bridal blouse designing, Aari work, stone work, embroidery, custom saree blouse stitching, salwar and suit tailoring. Established in 1994.",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "Near Dr. Chitra Clinic, Andavar Petrol Bunk, Trichy Road",
        "addressLocality": "Namakkal",
        "addressRegion": "Tamil Nadu",
        "postalCode": "637001",
        "addressCountry": "IN"
      },
      "areaServed": {"@type": "City", "name": "Namakkal"},
      "foundingDate": "1994"''',
    html, count=1, flags=re.S
)
if n != 1:
    raise SystemExit("Could not match the existing business JSON-LD; no changes saved.")

faq_nav = '<li><a href="#faqs">FAQs</a></li>'
if faq_nav not in html:
    html, n = re.subn(
        r'(<li><a href="#services">Services</a></li>)',
        r'\1\n                ' + faq_nav,
        html, count=1
    )
    if n != 1:
        raise SystemExit("Could not find Services navigation item; no changes saved.")

faq_marker = '    <!-- Why Choose Us -->'
faq_section = '''    <!-- Frequently Asked Questions -->
    <section id="faqs" class="services" aria-labelledby="faq-heading">
        <div class="container">
            <h2 id="faq-heading" style="text-align: center;">Frequently Asked Questions About Tailoring in Namakkal</h2>
            <div class="service-grid">
                <article class="service-card">
                    <h3>Where is Thilaga Tailor Shop located?</h3>
                    <p>Thilaga Tailor Shop is near Dr. Chitra Clinic and Andavar Petrol Bunk on Trichy Road, Namakkal, Tamil Nadu 637001.</p>
                </article>
                <article class="service-card">
                    <h3>What tailoring services are available?</h3>
                    <p>Services featured by the shop include bridal blouse designing, Aari work, stone work, heavy embroidery, custom saree blouses, salwar kameez, Anarkalis and Patiala suits.</p>
                </article>
                <article class="service-card">
                    <h3>Can I enquire about bridal blouse stitching?</h3>
                    <p>Contact the shop by WhatsApp or telephone to discuss bridal blouse designs, stitching requirements and appointment availability.</p>
                </article>
                <article class="service-card">
                    <h3>How can I contact Thilaga Tailor Shop?</h3>
                    <p>Call or WhatsApp +91 97513 99178 for service enquiries and booking information.</p>
                </article>
                <article class="service-card">
                    <h3>How long has the shop been established?</h3>
                    <p>Thilaga Tailor Shop was established in 1994 and states that it has more than 30 years of tailoring experience.</p>
                </article>
            </div>
        </div>
    </section>

'''
if faq_section not in html:
    if faq_marker not in html:
        raise SystemExit("Could not find FAQ insertion point; no changes saved.")
    html = html.replace(faq_marker, faq_section + faq_marker, 1)

html = html.replace("&copy; 2024 Thilaga Tailor Shop.", "&copy; 2026 Thilaga Tailor Shop.")
if html == original:
    raise SystemExit("No changes were applied.")

backup = index.with_name("index.html.backup-" + datetime.now().strftime("%Y%m%d-%H%M%S"))
shutil.copy2(index, backup)
index.write_text(html, encoding="utf-8")

for filename in ("robots.txt", "sitemap.xml"):
    source = root / filename
    if not source.exists():
        raise SystemExit(f"Missing {filename} in patch folder.")
    shutil.copy2(source, root / filename)

print("SEO patch applied.")
print(f"Backup created: {backup.name}")
print("Updated/created: index.html, robots.txt, sitemap.xml")
