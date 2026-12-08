"""Builds the multi-page portfolio. Run: python build.py  (writes the .html files next to this script)."""
from pathlib import Path
from html import escape

OUT = Path(__file__).parent
EMAIL = "ataukhan987@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/ata-ur-rehman-9ba748166"
GITHUB = "https://github.com/AtauKhan"
M = "assets/media/"
O = "assets/old/"

PAGES = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("experience.html", "Experience"),
    ("work.html", "Sales & marketing"),
    ("films.html", "Films"),
    ("visuals.html", "Posters & visuals"),
    ("data.html", "Data projects"),
    ("tools.html", "GitHub tools"),
    ("contact.html", "Contact"),
]
# Pages for one application: built and published, but kept out of the menu and search engines.
UNLISTED = {"infopro-digital.html"}


def layout(file, title, desc, body):
    nav = "".join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == file else ""}>{escape(n)}</a>'
        for f, n in PAGES if f != "index.html")
    foot = "".join(f'<a href="{f}">{escape(n)}</a>' for f, n in PAGES)
    t = "Ata-ur-Rehman (Atau)" if file == "index.html" else f"{title} | Ata-ur-Rehman"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(t)}</title>
<meta name="description" content="{escape(desc)}">{'<meta name="robots" content="noindex">' if file in UNLISTED else ''}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Source+Sans+3:wght@400;600;700&display=swap">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="name" href="index.html">Atau</a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav class="menu" id="menu" aria-label="Pages">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <span>Ata-ur-Rehman (Atau), Hong Kong. <a href="mailto:{EMAIL}">{EMAIL}</a></span>
  <nav aria-label="All pages">{foot}</nav>
</div></footer>
<script src="assets/site.js"></script>
</body>
</html>
"""


def head(h1, lede):
    return f'<section class="wrap head"><h1>{h1}</h1><p class="lede">{lede}</p></section>'


# ---------- Films (shared by home and films page) ----------
FILMS = [
    ("film-trailer", "LOGOS brand trailer", "Brand film, 2:00", "work"),
    ("film-shelf", "From film to shelf", "Factory film, 1:00", "work"),
    ("film-hero", "Printed in-house", "Factory cut, 0:30", "work"),
    ("film-retort", "Mono PP retort pouch", "Product launch, 0:26", "work"),
    ("film-microwave", "Microwave self-venting pouch", "Product film, 0:34", "work"),
    ("film-ppwr", "The PPWR deadline", "Explainer, 0:45", "work"),
    ("film-box", "A box a year", "Data story, 0:28", "work"),
    ("film-material", "One material", "Blueprint film, 0:32", "work"),
]


def film_card(f, title, meta):
    poster = M + f + ".jpg"
    return (f'<button class="film" type="button" data-film="{M}{f}.mp4" data-poster="{poster}" data-title="{escape(title)}">'
            f'<div class="pic"><img src="{poster}" alt="" loading="lazy"><span class="play">Play</span></div>'
            f'<h3>{escape(title)}</h3><p>{escape(meta)}</p></button>')


PLAYER = """<dialog class="player" id="player" aria-label="Film player">
  <div class="player-top"><h3>Film</h3><button class="close" type="button">Close</button></div>
  <video controls playsinline preload="none"></video>
</dialog>"""

# ---------- Home ----------
home = f"""
<section class="wrap hero">
  <div>
    <h1>Ata-ur-Rehman.</h1>
    <p class="lede">Sales, marketing and business development in Hong Kong. I closed <strong class="hl draw">two enterprise deals worth 160 million units a year</strong> within four months of joining LOGOS Packaging, and I build the <strong class="hl draw d2">marketing and sales tools</strong> behind them.</p>
    <div class="actions"><a class="btn" href="experience.html">See my experience</a><a class="btn light" href="contact.html">Get in touch</a></div>
  </div>
  <figure>
    <div class="reel"><video id="reel" src="{M}film-montage.mp4" poster="{M}film-montage.jpg" muted loop playsinline preload="metadata" aria-label="Montage of my brand films, launches and explainers"></video></div>
    <figcaption class="reel-cap">A montage of films I wrote and produced. <a href="films.html">Watch them in full</a>.</figcaption>
  </figure>
</section>

<section class="band ink"><div class="wrap">
  <h2>Two deals. Four months. 160 million units a year.</h2>
  <p class="sub">Units produced under those two contracts since you opened this page, at their combined 100M+ and 60M+ a year. About five every second.</p>
  <div class="count" id="count" aria-live="off">0</div>
</div></section>

<section class="band"><div class="wrap">
  <h2>Results</h2>
  <p class="sub">The numbers on my CV, with where each one happened.</p>
  <div class="ledger">
    <div><b>100M+</b><p>Annual units in the first major deal, closed inside four months.</p><small>Deal closing, LOGOS Packaging</small></div>
    <div><b>60M+</b><p>Annual units in the second, with a negotiated contract and rebate scheme.</p><small>Negotiation, LOGOS Packaging</small></div>
    <div><b>4</b><p>Sales and business systems built in-house: CRM, quotes, documents and projects.</p><small>Sales operations, LOGOS Packaging</small></div>
    <div><b>28%</b><p>More repeat orders and higher client retention.</p><small>Account management, Atlantica</small></div>
    <div><b>33%</b><p>Faster issue resolution across 10+ suppliers and 22+ orders a month.</p><small>Customer service, Atlantica</small></div>
    <div><b>80%</b><p>Less processing time from the Smart Leasing Projects website.</p><small>Digital, MTR</small></div>
  </div>
</div></section>

<section class="band mist"><div class="wrap">
  <h2>Explore</h2>
  <div class="dir">
    <a href="about.html"><h3>About</h3><p>Who I am, what I bring and the roles I fit.</p></a>
    <a href="experience.html"><h3>Experience</h3><p>Five Hong Kong companies, from DHL to LOGOS, plus education and skills.</p></a>
    <a href="work.html"><h3>Sales &amp; marketing</h3><p>Websites, sales systems, brochures, launches and research.</p></a>
    <a href="films.html"><h3>Films</h3><p>Brand films, product launches, explainers and data stories.</p></a>
    <a href="visuals.html"><h3>Posters &amp; visuals</h3><p>Posters, brochures, sales sheets, social posts and campaign graphics.</p></a>
    <a href="data.html"><h3>Data projects</h3><p>Excel, SQL, Python, Power BI and Tableau work.</p></a>
    <a href="tools.html"><h3>GitHub tools</h3><p>Free browser tools for sales, outreach and everyday life.</p></a>
  </div>
</div></section>
"""

# ---------- About ----------
bring = [
    ("B2B sales and closing", "Two enterprise deals closed in four months. Contract and rebate terms negotiated directly with customers.", "LOGOS"),
    ("Key accounts and retention", "Repeat orders and retention up 28% through proactive account management.", "Atlantica, LOGOS"),
    ("Business development", "New markets and customers found through research, trade shows, import data and AI-assisted prospecting.", "LOGOS"),
    ("Marketing and brand", "Company-wide collateral, a brochure series, product launches and input on brand positioning.", "LOGOS"),
    ("Digital and content", "Websites, films, LinkedIn campaigns, A/B testing and campaigns for events with 10,000+ visitors.", "MTR, GREEN Hospitality, LOGOS"),
    ("Sales operations and AI", "CRM, quoting and document systems built in-house, plus AI tools and automated workflows for the team.", "LOGOS"),
    ("Operations and supply chain", "10+ suppliers and 22+ live orders a month coordinated, with shipments, tracking and documents handled end to end.", "Atlantica, DHL"),
    ("Trade shows and events", "Booth graphics for an exhibition at BITEC Bangkok, the Saudi Food 2026 trade-show report, and a Hong Kong Tourism Board event with 10,000+ visitors.", "LOGOS, GREEN Hospitality"),
    ("Data and reporting", "Excel, SQL, Python and Power BI analysis, pricing research and performance reviews presented to the CEO.", "LOGOS, MTR, DHL"),
]
about = head("A seller who can also market and build.",
             "I'm Atau, Ata-ur-Rehman. I work in B2B sales, marketing and business development in Hong Kong.") + f"""
<section class="band" style="padding-top:8px"><div class="wrap story">
  <div class="prose">
    <p>My path started in operations. Four years at DHL taught me how goods really move: dispatch systems handling 9,000+ packages an hour, 20+ vendors, customs papers and delivery deadlines.</p>
    <p>While studying marketing at The Hang Seng University of Hong Kong, I learned to work with data. Excel, SQL, Python and Power BI became my tools, first in my own projects and then at MTR, where I analysed revenue and rent data and helped build the Smart Leasing website. At GREEN Hospitality I ran social media and email campaigns for a Christmas event with the Hong Kong Tourism Board that drew over 10,000 visitors.</p>
    <p>At Atlantica I moved into business development and account management, growing repeat orders by 28%. Today I'm Sales and Marketing Manager at LOGOS Packaging, a flexible packaging manufacturer, where I report to the CEO. I closed two enterprise deals in my first four months, and I build the CRM, quoting tools, films and campaigns that support the sales team.</p>
  </div>
  <figure><div class="shot"><img src="{O}123333.jpeg" alt="Hong Kong harbour and skyline at sunset" loading="lazy"></div><figcaption>Based in Hong Kong.</figcaption></figure>
</div></section>

<section class="band mist"><div class="wrap">
  <h2>What I bring</h2>
  <p class="sub">Each strength, with the evidence and where it comes from.</p>
  <div class="cols">{"".join(f'<div class="block"><h3>{escape(h)}</h3><p>{escape(p)}</p><small>{escape(s)}</small></div>' for h, p, s in bring)}</div>
</div></section>

<section class="band"><div class="wrap">
  <h2>Roles I fit</h2>
  <ul class="tags"><li>Sales Manager</li><li>Account Manager</li><li>Key Account Manager</li><li>Regional Sales Manager, Asia Pacific</li><li>Exhibition and trade-show sales</li><li>Business Development Manager</li><li>Marketing Manager</li><li>Digital Marketing Manager</li><li>Brand and Content Marketing</li><li>Partnerships</li><li>Sales Operations</li><li>Customer Success</li><li>Commercial Strategy</li><li>Data and Marketing Analyst</li></ul>
  <h2 class="mt">Industries</h2>
  <ul class="tags"><li>Packaging manufacturing</li><li>Manufacturing and FMCG supply</li><li>Trade shows and events</li><li>Logistics</li><li>Transport and property</li><li>Hospitality and events</li><li>B2B trading and sourcing</li></ul>
  <h2 class="mt">Leadership</h2>
  <div class="cols two">
    <div class="block"><h3>EM-Power Society</h3><p>Social Operations Officer, July 2022 to June 2024. Planned and ran society events, represented the society at workshops and fairs, and produced its social media content.</p></div>
    <div class="block"><h3>UOW College</h3><p>Student Mentor, August 2020 to July 2022. Supported students with coursework, answered assignment questions and helped students build their English.</p></div>
  </div>
</div></section>
"""

# ---------- Experience ----------
jobs = [
    ("Sales and Marketing Manager", "LOGOS Packaging Holdings Ltd", "Jun 2026 to present, reporting to the CEO", True, [
        "Closed two major deals within four months: 100M+ and 60M+ annual packaging units.",
        "Negotiated complex commercial terms, including a customer contract and rebate scheme.",
        "Manage B2B key accounts and open new customers and markets.",
        "Built four internal systems: CRM, document, quotation and project management.",
        "Brought in AI integration, digital workflows, interactive websites and online forms.",
        "Produced company-wide marketing material and contributed to brand positioning."]),
    ("Business Development Manager", "Atlantica Corporation Limited", "Oct 2023 to Jun 2026", False, [
        "Grew repeat orders and client retention by 28%.",
        "Coordinated 10+ suppliers and logistics partners across 22+ active orders a month.",
        "Cut average issue-resolution time by 33%."]),
    ("Retail Station / Management Intern", "MTR Corporation Limited", "Jun 2023 to Aug 2023", False, [
        "Helped build the MTR Shops leasing website (leasing.mtrshops.com.hk), reducing processing time by 80%, and used Python to gather and store its data.",
        "Worked on the marketing for the leasing website and MTR Mobile.",
        "Analysed revenue and rent data in Excel and Power BI to guide marketing campaigns.",
        "Supported MTR Mobile, digital marketing campaigns and A/B testing."]),
    ("Digital Marketing and Event Management Intern", "GREEN Hospitality", "Dec 2022 to Jan 2023", False, [
        "Ran daily social media posts across channels, lifting engagement by 15%.",
        "Helped deliver the Christmas Wonderland event with the Hong Kong Tourism Board: 10,000+ visitors.",
        "Redesigned email campaigns: open rates up 15%, conversions up 25%."]),
    ("Operations Coordinator", "DHL Logistics", "Feb 2018 to Feb 2022", False, [
        "Ran a dispatch system handling 9,000+ packages an hour with an error rate under 1%.",
        "Worked with 20+ vendors for 95% accuracy and 97% on-time delivery.",
        "Checked invoices and shipping manifests for customs compliance, and tracked KPIs in Excel."]),
]


def job_html(title, org, when, now, items):
    return (f'<article class="job"><div><h3>{escape(title)}</h3><p class="org">{escape(org)}</p><p class="when">{escape(when)}</p>'
            f'{"<span class=now>Current role</span>" if now else ""}</div><ul>{"".join(f"<li>{escape(i)}</li>" for i in items)}</ul></article>')


skills = [
    ("Sales and commercial", ["B2B sales", "Business development", "Key accounts", "Pipeline management", "Lead generation", "Contract negotiation", "Pricing and quotations", "Forecasting", "Client retention", "Market expansion"]),
    ("Marketing and creative", ["Marketing strategy", "Market research", "Brand films", "Brochures", "LinkedIn campaigns", "Email marketing", "Social media", "SEO and SEM", "A/B testing", "Event marketing"]),
    ("Data and analytics", ["Excel dashboards", "SQL", "Python", "Power BI", "Tableau", "Google Analytics", "Data cleaning", "Data visualisation", "Sales reporting"]),
    ("Operations and technology", ["CRM development", "Dynamics 365", "AI integration", "AI agents", "Web apps", "Digital transformation", "Project management", "Supplier coordination", "Cross-border logistics"]),
]
mtr = [("Visual_10_fare_discount.png.jpg", "Fare discount offer visual"), ("visual_3000_points_Chinese.png.jpg", "3,000 MTR Points offer visual, Chinese"),
       ("visual_Ecoupon.png.jpg", "eCoupon offer visual"), ("10_email.PNG", "Fare discount email"), ("3000_email.PNG", "MTR Points email"),
       ("egv_email.PNG", "eCoupon email")]
experience = head("Experience", "Logistics, account management, digital marketing, events and B2B sales, across five Hong Kong companies.") + f"""
<section class="wrap">{"".join(job_html(*j) for j in jobs)}</section>


<section class="band"><div class="wrap">
  <h2>Skills</h2>
  <div class="skills">{"".join(f'<div><h3>{escape(h)}</h3><ul class="tags">{"".join(f"<li>{escape(s)}</li>" for s in items)}</ul></div>' for h, items in skills)}</div>
  <h2 class="mt">Education</h2>
  <div class="cols two">
    <div class="block"><h3>Aspire Leaders Program</h3><p>Harvard University / Aspire Institute, November 2026</p></div>
    <div class="block"><h3>BBA (Hons) in Marketing</h3><p>The Hang Seng University of Hong Kong, 2020 to 2024. Second Class Honours, Division 1.</p></div>
  </div>
  <div class="actions"><a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">Full profile on LinkedIn</a></div>
</div></section>
"""

# ---------- Sales & marketing work ----------
built = [
    ("CRM", "Customers, accounts and pipeline in one place, with clear visibility for management. Refined over 16 versions."),
    ("Management system", "Project management and document control, so every job and file has an owner and a status."),
    ("AI lead research agents", "AI agents on a local model that research markets, find and qualify new prospects, and export the leads to Excel."),
    ("Automatic file organiser", "Files every document into the right customer and project folder, logs each move and sends a daily report."),
    ("Outreach pipeline", "Finds new buyers from import data, checks them on the web, drafts personal emails and sends them once a sample is approved."),
    ("AI training", "A training deck that brings AI tools and digital workflows into everyday admin and sales work."),
]
papers = [
    ("New product market research", "Sizing an opportunity for coconut cream in retort pouches."),
    ("Pricing playbook", "How raw-material prices pass through to customer pricing in 2027."),
    ("Regulation brief", "What California SB 54 means for customers' products."),
    ("Saudi Food 2026", "International trade-show trip report for management."),
    ("Executive presentation", "Company pitch for senior buyers."),
    ("Sales performance reviews", "Results reported to the CEO."),
]
work = head("Sales and marketing work", "Websites and systems I built, plus the campaigns, collateral and research behind the sales.") + f"""
<section class="wrap">
  <div class="feature"><div><h2>A website that sells</h2><p>An interactive 3D product configurator. Visitors build their product, compare options and ask for a quote, so browsing turns into qualified leads.</p><ul class="tags"><li>Lead generation</li><li>Conversion</li><li>React</li><li>Three.js</li></ul></div>
    <div class="shot"><img src="{M}shot-3d.jpg" alt="3D packaging configurator website with a pouch and format choices" loading="lazy"></div></div>
  <div class="feature"><div><h2>Casanoble</h2><p>A retail website for a furniture brand, with a product configurator and live pricing that leads visitors to book a consultation.</p></div>
    <div class="shot"><img src="{M}shot-casanoble.jpg" alt="Casanoble furniture website with a sofa configurator and live price" loading="lazy"></div></div>
  <div class="feature"><div><h2>Quotation form</h2><p>A guided customer form that captures every requirement up front, so quotes go out faster.</p></div>
    <div class="shot"><img src="{M}shot-quote.jpg" alt="Step-by-step customer requirement and quotation form" loading="lazy"></div></div>
</section>

<section class="band mist"><div class="wrap">
  <div class="feature" style="padding-top:0"><div><h2>MTR Shops leasing website</h2>
    <p>The website where brands find and apply for shops in MTR stations. During my internship at MTR I helped build it, gathering and storing its data with Python, and worked on its marketing and A/B testing. It cut leasing processing time by 80%.</p>
    <ul class="tags"><li>Lead generation</li><li>Leasing</li><li>Digital marketing</li><li>Python</li></ul>
    <div class="actions"><a class="btn" href="https://leasing.mtrshops.com.hk/en" target="_blank" rel="noopener">Visit the live site</a></div></div>
    <div class="shot"><img src="{M}shot-mtr-leasing.jpg" alt="MTR Shops leasing website home page: unlock business potential with station leasing opportunities" loading="lazy"></div></div>
  <div class="cols two">
    <figure><div class="shot"><img src="{M}shot-mtr-tours.jpg" alt="360-degree virtual tours of MTR stations" loading="lazy"></div><figcaption>360° virtual tours of stations, so brands can see a location before they visit.</figcaption></figure>
    <figure><div class="shot"><img src="{M}shot-mtr-shops.jpg" alt="Available shops for lease with floor area and location" loading="lazy"></div><figcaption>Available shops with floor area and location, each linked to an enquiry.</figcaption></figure>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>Sales systems and AI</h2>
  <p class="sub">Tools I built for the sales team at LOGOS Packaging.</p>
  <div class="cols">{"".join(f'<div class="block"><h3>{escape(h)}</h3><p>{escape(p)}</p></div>' for h, p in built)}</div>
</div></section>

<section class="band mist"><div class="wrap">
  <h2>Campaigns and collateral</h2>
  <p class="sub">A four-brochure sales series, a multi-channel product launch, trade-show graphics and a buyer's guide.</p>
  <div class="shelf">
    <figure><img src="{M}brochure-1.jpg" alt="Company profile brochure cover" loading="lazy"><figcaption>Company profile</figcaption></figure>
    <figure><img src="{M}brochure-2.jpg" alt="Pet food brochure cover" loading="lazy"><figcaption>Pet food</figcaption></figure>
    <figure><img src="{M}brochure-3.jpg" alt="Food and beverage brochure cover" loading="lazy"><figcaption>Food and beverage</figcaption></figure>
    <figure><img src="{M}brochure-4.jpg" alt="Mono-material brochure cover" loading="lazy"><figcaption>Mono-material</figcaption></figure>
  </div>
  <div class="cols two mt">
    <figure><div class="posts"><img src="{M}post-1.jpg" alt="Launch post" loading="lazy"><img src="{M}post-2.jpg" alt="Sustainability post" loading="lazy"><img src="{M}post-3.jpg" alt="Technical post" loading="lazy"></div>
      <figcaption>One launch, every channel: three LinkedIn posts, a launch film and a sales sheet.</figcaption></figure>
    <figure><div class="shot"><img src="{M}guide-pet.jpg" alt="Premium pet food packaging trade-show graphic" loading="lazy" style="max-height:340px;margin:auto"></div>
      <figcaption>Trade-show graphics for an international exhibition at BITEC, Bangkok.</figcaption></figure>
  </div>
  <figure class="mt"><div class="shot"><img src="{M}guide-mono.jpg" alt="Infographic: moving to mono-material packaging, four key areas" loading="lazy"></div>
    <figcaption>A buyer's guide to a regulation change that opens sales conversations.</figcaption></figure>
</div></section>

<section class="band"><div class="wrap">
  <h2>MTR campaign work</h2>
  <p class="sub">First-time offer visuals, emails and a push notification I worked on for MTR Mobile station retail promotions in summer 2023.</p>
  <div class="mtr">{"".join(f'<figure><div class="shot"><img src="{O}{f}" alt="{escape(a)}" loading="lazy"></div><figcaption>{escape(a)}</figcaption></figure>' for f, a in mtr)}</div>
  <figure class="mt" style="max-width:520px"><div class="shot"><img src="{O}Push.png" alt="MTR Mobile push notifications in Chinese and English" loading="lazy"></div><figcaption>Push notifications, Chinese and English</figcaption></figure>
</div></section>

<section class="band mist"><div class="wrap">
  <h2>Research and strategy</h2>
  <p class="sub">Market research, pricing analysis, regulation briefs and trip reports for management and customers.</p>
  <div class="cols">{"".join(f'<div class="block"><h3>{escape(h)}</h3><p>{escape(p)}</p></div>' for h, p in papers)}</div>
</div></section>
"""

# ---------- Films ----------
films = head("Films", "Brand films, product launches, explainers and data stories. I wrote and produced them with AI and video tools.") + f"""
<section class="band ink"><div class="wrap">
  <h2>Films for LOGOS Packaging</h2>
  <p class="sub">Made for a flexible packaging manufacturer. Select a film to play it.</p>
  <div class="films">{"".join(film_card(f, t, m) for f, t, m, k in FILMS if k == "work")}</div>
</div></section>
{PLAYER}
"""

# ---------- Posters & visuals ----------
P = "assets/posters/"
VIS = [
    ("Posters", "A stall poster for Side project, a small local business. I made the final poster plus three style options.", "tall", [
        (P + "side-corner.jpg", "Side project stall poster, final version"),
        (P + "side-midnight-velvet.jpg", "Side project, Midnight Velvet style"),
        (P + "side-bazaar-day.jpg", "Side project, Bazaar Day style"),
        (P + "side-granny-square.jpg", "Side project, Granny Square style"),
    ]),
    ("Brochures and sales sheets", "Sales collateral for LOGOS Packaging: a four-brochure series and a one-page product sheet for the Mono PP retort pouch launch.", "tall", [
        (M + "brochure-1.jpg", "Company profile brochure"),
        (M + "brochure-2.jpg", "Pet food brochure"),
        (M + "brochure-3.jpg", "Food and beverage brochure"),
        (M + "brochure-4.jpg", "Mono-material brochure"),
        (P + "mono-pp-sales-sheet-1.jpg", "Mono PP retort pouch product sheet"),
    ]),
    ("Social posts and trade-show graphics", "LinkedIn launch posts, a trade-show graphic for BITEC Bangkok and a buyer's guide infographic.", "square", [
        (M + "post-1.jpg", "LinkedIn launch post"),
        (M + "post-2.jpg", "LinkedIn sustainability post"),
        (M + "post-3.jpg", "LinkedIn technical post"),
        (M + "guide-pet.jpg", "Pet food packaging trade-show graphic"),
        (M + "guide-mono.jpg", "Mono-material packaging guide infographic"),
    ]),
    ("MTR campaign visuals", "Offer visuals, emails, push notifications and a how-to guide for MTR Mobile station retail promotions, summer 2023.", "wide", [
        (O + "Visual_10_fare_discount.png.jpg", "$10 fare discount offer visual"),
        (O + "visual_3000_points_Chinese.png.jpg", "3,000 MTR Points offer visual, Chinese"),
        (O + "visual_Ecoupon.png.jpg", "$10 eCoupon offer visual"),
        (P + "mtr-tutorial-1.jpg", "Point earning tutorial, steps 1 to 3"),
        (P + "mtr-tutorial-2.jpg", "Point earning tutorial, steps 4 to 6"),
        (O + "Push.png", "MTR Mobile push notifications"),
        (O + "10_email.PNG", "Fare discount email"),
        (O + "3000_email.PNG", "MTR Points email"),
        (O + "egv_email.PNG", "eCoupon email"),
    ]),
    ("Dashboards", "Data dashboards from my analytics projects.", "wide", [
        (O + "sales.png", "Retail pricing analytics dashboard"),
        (O + "eco.png", "E-commerce retail dashboard"),
        (O + "Flight.png", "Flight ticket prices dashboard"),
        (O + "InstagramCloneDashboard.png", "Instagram clone data analysis dashboard"),
    ]),
    ("Photography", "Hong Kong, from the harbour and the hills.", "tall", [
        (P + "hong-kong-hike.jpg", "Looking over Hong Kong from a hilltop"),
        (O + "123333.jpeg", "Hong Kong harbour and skyline at sunset"),
    ]),
]
visuals = head("Posters and visuals", "Posters, brochures, sales sheets, social posts, campaign graphics and dashboards. Select any image to see it full size.") + "".join(
    f'<section class="band{" mist" if i % 2 else ""}"><div class="wrap"><h2>{escape(t)}</h2><p class="sub">{escape(d)}</p>'
    f'<div class="vis {shape}">'
    + "".join(f'<figure><button class="zoom" type="button" data-full="{src}" data-cap="{escape(cap)}"><img src="{src}" alt="{escape(cap)}" loading="lazy"></button><figcaption>{escape(cap)}</figcaption></figure>' for src, cap in items)
    + '</div></div></section>' for i, (t, d, shape, items) in enumerate(VIS)) + """
<dialog class="lightbox" id="lightbox" aria-label="Image viewer">
  <div class="player-top"><h3>Image</h3><button class="close" type="button">Close</button></div>
  <img src="" alt="">
</dialog>
"""

# ---------- Tailored application page (not in the menu) ----------
FIT = [
    ("Commercial development across Asia Pacific",
     "Based in Hong Kong, I work between head office and our factories in mainland China, and I've worked on trade-show projects for Saudi Arabia and Bangkok. I find and open new B2B customers and markets for LOGOS Packaging."),
    ("Growing revenue and negotiating high-value packages",
     "Within four months at LOGOS I closed two enterprise deals worth 100M+ and 60M+ packaging units a year, and negotiated the customer contract and rebate scheme myself."),
    ("Finding new exhibitors in the packaging ecosystem",
     "I sell for exactly the kind of company that exhibits at packaging shows: a packaging manufacturer. I prospect through trade-show research, import data and AI research agents I built, then score and qualify each lead."),
    ("Key accounts and cross-selling",
     "At Atlantica I grew repeat orders and client retention by 28%. At LOGOS I manage B2B key accounts and look for the next product each customer can use."),
    ("The full exhibitor lifecycle",
     "I run outreach from first contact to signed deal: researched prospects, personal emails, planned follow-ups and negotiation, then onboarding and account care after the sale."),
    ("Representing the brand at industry events",
     "I prepared booth graphics for an international exhibition at BITEC, Bangkok, wrote the Saudi Food 2026 trade-show report for management, and helped deliver a Hong Kong Tourism Board event with 10,000+ visitors."),
    ("CRM pipeline, forecast and reporting",
     "I built our company CRM over 16 versions, plus quoting and project systems. I keep a forecast and report sales performance directly to the CEO."),
    ("Working with marketing, operations and event teams",
     "I also run marketing at LOGOS: brochures, launch films, LinkedIn campaigns and trade-show material. Before that I coordinated 10+ suppliers and 22+ live orders a month, and spent four years in operations at DHL."),
]
PLAN = [
    ("First 30 days", "Learn the MakeUp in and LUXE PACK offer, the pricing of booths, sponsorships and communication tools, and the current Asia Pacific accounts. Meet the key exhibitors with the Sales Director."),
    ("Days 31 to 60", "Build a scored prospect list by country and segment: packaging suppliers, OEM and ODM makers, decoration and beauty tech. Start outreach and book meetings around Cosmoprof Asia and other regional shows."),
    ("Days 61 to 90", "Close the first new exhibitors, rebook returning ones early, and put cross-selling between MakeUp in and LUXE PACK into every account plan. Report pipeline and forecast every week."),
]
apply = f"""
<section class="wrap hero" style="grid-template-columns:1fr">
  <div>
    <p class="lede" style="margin:0 0 10px;font-weight:700;color:var(--ink)">For the Infopro Digital hiring team: Sales Manager, Asia Pacific, MakeUp in and LUXE PACK</p>
    <h1 style="max-width:18ch">I sell packaging. Now I want to sell the shows packaging companies need.</h1>
    <p class="lede">I'm Ata-ur-Rehman, Sales and Marketing Manager at LOGOS Packaging in Hong Kong. I know the exhibitor's side of the booth: what a packaging supplier needs from a show, how it decides to buy, and how it measures the return. In my first four months I closed <strong class="hl draw">two enterprise deals worth 160 million units a year</strong>.</p>
    <div class="actions"><a class="btn" href="mailto:{EMAIL}?subject=Sales%20Manager%2C%20Asia%20Pacific">Email me</a><a class="btn light" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a class="btn light" href="experience.html">Full experience</a></div>
  </div>
</section>

<section class="band ink"><div class="wrap">
  <h2>Results that match the brief</h2>
  <div class="ledger" style="border-top-color:#fff">
    <div><b>160M+</b><p>Annual packaging units across two enterprise deals, closed within four months.</p><small style="color:#b8c4d6">Revenue generation</small></div>
    <div><b>28%</b><p>More repeat orders and higher client retention.</p><small style="color:#b8c4d6">Key account management</small></div>
    <div><b>10,000+</b><p>Visitors at a Hong Kong Tourism Board event I helped deliver.</p><small style="color:#b8c4d6">Events</small></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>What the role needs, and what I've done</h2>
  <p class="sub">Each responsibility in the job description, matched with my experience.</p>
  <div class="tools">{"".join(f'<div class="tool" style="grid-template-columns:minmax(0,4fr) minmax(0,8fr)"><h3>{escape(h)}</h3><p>{escape(p)}</p></div>' for h, p in FIT)}</div>
</div></section>

<section class="band mist"><div class="wrap">
  <h2>From the exhibitor's side</h2>
  <p class="sub">Material I've made to sell packaging at shows and to buyers.</p>
  <div class="cols">
    <figure><div class="shot"><img src="{M}guide-pet.jpg" alt="Trade-show graphic for an international exhibition at BITEC, Bangkok" loading="lazy"></div><figcaption>Booth graphics, BITEC Bangkok</figcaption></figure>
    <figure><div class="shot"><img src="assets/posters/mono-pp-sales-sheet-1.jpg" alt="Mono PP retort pouch product sheet" loading="lazy"></div><figcaption>Product sheet for a launch</figcaption></figure>
    <figure><div class="shot"><img src="{M}brochure-1.jpg" alt="Company profile brochure" loading="lazy"></div><figcaption>Company brochure series</figcaption></figure>
  </div>
  <div class="actions"><a class="btn light" href="work.html">Sales and marketing work</a><a class="btn light" href="films.html">Launch films</a></div>
</div></section>

<section class="band"><div class="wrap">
  <h2>How I'd start</h2>
  <p class="sub">A first plan, to refine with the Asia Pacific Sales Director.</p>
  <div class="cols">{"".join(f'<div class="block"><h3>{escape(h)}</h3><p>{escape(p)}</p></div>' for h, p in PLAN)}</div>
</div></section>

<section class="band mist"><div class="wrap">
  <h2>Let's talk.</h2>
  <p class="sub">Based in Hong Kong.</p>
  <p class="mail" id="email">{EMAIL}</p>
  <div class="actions"><button class="btn" id="copy" type="button">Copy email</button><a class="btn light" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div>
</div></section>
"""

# ---------- Data projects ----------
GH = "https://github.com/AtauKhan/PortfolioProjects/blob/main/"
dproj = [
    ("Fake_call.jpeg", "Data cleaning and dashboard in Excel", "Takes the raw Real World Fake Data call-centre dataset and builds an interactive Excel dashboard from it.", [("View workbook", "Atau_Real-World-Fake-Data.xlsx")]),
    ("Houses.jpeg", "Data cleaning in SQL", "Transforms raw housing data in SQL Server so it's ready for analysis.", [("View SQL", "Housing_Data_SQL.sql")]),
    ("Covid.webp", "COVID-19 data exploration", "Explores global COVID-19 data with SQL Server queries.", [("View SQL", "COVID_SQL.sql")]),
    ("amzon.jpg", "Amazon web scraper in Python", "Scrapes Amazon product pages to track and analyse prices.", [("View notebook", "Amazon%20Web%20Scraper%20Project.ipynb")]),
    ("python.jpg", "Automated API extraction in Python", "Pulls Amazon product data through an API on a schedule and appends it for price analysis.", [("View notebook", "Automate%20API%20Extraction%20%2B%20Appending%20Data.ipynb")]),
    ("Debt.jpeg", "Debt data presentation", "Cleans and visualises bilateral debt data into a presentation for senior leaders.", [("View slides", "Presentation_Debt.pptx"), ("View Excel", "Presentation-Data-Analysis.xlsx")]),
    ("Movies.jpeg", "Movie correlation in Python", "Investigates which film attributes correlate with box-office success.", [("View notebook", "Python%20-%20Movie.ipynb")]),
    ("cienema.jpeg", "Market entry with data", "Uses data to guide a company's entry into the film industry.", [("View report", "Python_02.docx")]),
]
dash = [("sales.png", "Retail pricing analytics"), ("eco.png", "E-commerce retail dashboard"),
        ("Flight.png", "Flight ticket prices dashboard"), ("InstagramCloneDashboard.png", "Instagram clone data analysis")]
data = head("Data projects", "Analysis and dashboards in Excel, SQL, Python, Power BI and Tableau. The files are on GitHub.") + f"""
<section class="wrap">
  <div class="proj">{"".join(
    f'<article><img src="{O}{img}" alt="" loading="lazy"><h3>{escape(t)}</h3><p>{escape(d)}</p><div class="links">'
    + "".join(f'<a href="{GH}{u}" target="_blank" rel="noopener">{escape(l)}</a>' for l, u in links) + '</div></article>'
    for img, t, d, links in dproj)}</div>
</section>
<section class="band mist mt"><div class="wrap">
  <h2>Dashboards</h2>
  <p class="sub">Dashboards I designed in Power BI and Tableau.</p>
  <div class="cols two">{"".join(f'<figure><div class="shot"><img src="{O}{f}" alt="{escape(a)} dashboard" loading="lazy"></div><figcaption>{escape(a)}</figcaption></figure>' for f, a in dash)}</div>
  <div class="actions"><a class="btn" href="https://github.com/AtauKhan/PortfolioProjects" target="_blank" rel="noopener">All files on GitHub</a></div>
</div></section>
"""

# ---------- GitHub tools ----------
tool_groups = [
    ("Sales and outreach", "A five-step toolkit: score leads, plan the cadence, write the email, track the deal and learn how AI agents can help.", [
        ("lead-scoring-tool", "Lead Scoring Tool", "Scores B2B leads 0 to 100 against your ideal customer, with adjustable weights and CSV export."),
        ("outreach-cadence-planner", "Outreach Cadence Planner", "Plans email, LinkedIn and call touches on real dates and exports them to your calendar."),
        ("cold-email-builder", "Cold Email Builder", "Drafts a personal first email with PAS, AIDA or a trigger opener, and scores it out of 100."),
        ("sales-pipeline-board", "Sales Pipeline Board", "Drag deals through the stages and watch the weighted forecast and win rate update."),
        ("ai-sales-agents-explained", "AI Sales Agents, Explained", "Seven types of AI agent with sales examples, a multi-agent outreach simulation and a how-to deck."),
    ]),
    ("Packaging and business", "Tools from my work in flexible packaging and sales reporting.", [
        ("pouch-cost-calculator", "Pouch Cost Calculator", "Gives a rough per-unit cost for a flexible packaging pouch."),
        ("packaging-materials-guide", "Packaging Materials Guide", "An interactive guide to packaging films, from PET and foil to kraft paper and PLA."),
        ("sales-kpi-dashboard", "Sales KPI Dashboard", "A sales dashboard built in plain HTML, CSS and SVG."),
        ("meeting-time-planner", "Meeting Time Planner", "Finds working hours that overlap across cities, for calls with overseas customers."),
    ]),
    ("Everyday", "Small personal tools.", [
        ("habit-tracker", "Habit Tracker", "Tick off habits for the last seven days and see your streak."),
        ("focus-timer", "Focus Timer", "A Pomodoro timer with 25-minute focus sessions and short breaks."),
        ("expense-splitter", "Expense Splitter", "Splits shared costs and shows who owes whom."),
        ("typing-speed-test", "Typing Speed Test", "Measures words per minute and accuracy in 15, 30 or 60-second rounds."),
    ]),
]
tools = head("GitHub tools", "Free tools that run in the browser. No sign-up, and your data stays on your device.") + "".join(
    f'<section class="band{" mist" if i % 2 else ""}"><div class="wrap"><h2>{escape(g)}</h2><p class="sub">{escape(gd)}</p><div class="tools">'
    + "".join(f'<div class="tool"><h3>{escape(n)}</h3><p>{escape(d)}</p><div class="links"><a href="https://ataukhan.github.io/{r}/" target="_blank" rel="noopener">Open</a><a href="{GITHUB}/{r}" target="_blank" rel="noopener">Code</a></div></div>' for r, n, d in items)
    + '</div></div></section>' for i, (g, gd, items) in enumerate(tool_groups)) + f"""
<section class="wrap"><div class="actions"><a class="btn" href="{GITHUB}" target="_blank" rel="noopener">All repositories on GitHub</a></div></section>
"""

# ---------- Contact ----------
contact = head("Let's talk.", "Based in Hong Kong. Open to sales, marketing and business development roles.") + f"""
<section class="wrap">
  <p class="mail" id="email">{EMAIL}</p>
  <div class="actions">
    <button class="btn" id="copy" type="button">Copy email</button>
    <a class="btn light" href="mailto:{EMAIL}">Send an email</a>
    <a class="btn light" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
    <a class="btn light" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>
  </div>
</section>
"""

CONTENT = {
    "index.html": ("Home", "Ata-ur-Rehman (Atau): B2B sales, business development and marketing in Hong Kong.", home),
    "about.html": ("About", "About Ata-ur-Rehman: background, strengths, roles and leadership.", about),
    "experience.html": ("Experience", "Work history, campaign work, skills and education.", experience),
    "work.html": ("Sales & marketing", "Websites, sales systems, campaigns, collateral and research.", work),
    "films.html": ("Films", "Brand films, product launches, explainers and data stories.", films),
    "visuals.html": ("Posters & visuals", "Posters, brochures, sales sheets, social posts, campaign graphics and dashboards.", visuals),
    "data.html": ("Data projects", "Excel, SQL, Python, Power BI and Tableau projects.", data),
    "tools.html": ("GitHub tools", "Free browser tools for sales, outreach and everyday use.", tools),
    "contact.html": ("Contact", "Contact Ata-ur-Rehman.", contact),
    "infopro-digital.html": ("Sales Manager, Asia Pacific", "Ata-ur-Rehman's application for Sales Manager, Asia Pacific, MakeUp in and LUXE PACK.", apply),
}

for f, (t, d, b) in CONTENT.items():
    (OUT / f).write_text(layout(f, t, d, b), encoding="utf-8")
    print("wrote", f)
