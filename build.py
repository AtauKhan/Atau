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
    ("sales.html", "Sales"),
    ("marketing.html", "Marketing"),
    ("films.html", "Films"),
    ("visuals.html", "Posters & visuals"),
    ("data.html", "Data projects"),
    ("tools.html", "Tools I build"),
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
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2310233f'/%3E%3Ctext x='32' y='45' font-family='Arial,sans-serif' font-weight='800' font-size='38' text-anchor='middle' fill='%23ffe14d'%3EA%3C/text%3E%3C/svg%3E">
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
    ("film-spout-ppwr", "Mono PE spout pouch: ready for 2030?", "Product film, 0:36", "work"),
    ("film-trailer", "LOGOS brand trailer", "Brand film, 2:00", "work"),
    ("film-shelf", "From film to shelf", "Factory film, 1:00", "work"),
    ("film-hero", "Printed in-house", "Factory cut, 0:30", "work"),
    ("film-retort", "Mono PP retort pouch", "Product launch, 0:26", "work"),
    ("film-microwave", "Microwave self-venting pouch", "Product film, 0:34", "work"),
    ("film-ppwr", "The PPWR deadline", "Explainer, 0:45", "work"),
    ("film-box", "A box a year", "Data story, 0:28", "work"),
    ("film-material", "One material", "Blueprint film, 0:32", "work"),
]


LI_FILMS = [
    ("li-splitflap", "Departures board", "LinkedIn film, 0:25"),
    ("li-brief", "Can a retort pouch be recyclable?", "LinkedIn film, 0:25"),
    ("li-qc", "Retort pouch quality control", "Pet food, 0:15"),
    ("li-dry-standup", "Dry pet food stand-up pouch", "Pet food, 0:14"),
    ("li-wet-pet", "Wet pet food retort pouch", "Pet food, 0:10"),
    ("li-pasta", "Pasta sauce beyond the jar", "Ready meals, 0:13"),
    ("li-lid", "Mono lidding film", "Meal cups, 0:12"),
    ("li-ready-meal", "Ready meal retort pouch", "Ready meals, 0:07"),
    ("li-dry-flatbottom", "Dry pet food flat bottom bag", "Pet food, 0:13"),
    ("li-sustainable", "Flexible and future ready", "Sustainability, 0:36"),
    ("li-recyclable", "Fully recyclable packaging", "Mono material, 0:07"),
    ("li-monopp", "Meet the Mono PP retort pouch", "Product launch, 0:43"),
    ("li-flatbottom", "Flat bottom pouch", "Product video, 0:19"),
    ("li-spout", "Spout pouch", "Product video, 0:17"),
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
    <div><b>25+</b><p>Key accounts I manage, while building a strong pipeline of new business.</p><small>Key account management, LOGOS Packaging</small></div>
    <div><b>28%</b><p>More repeat orders and higher client retention.</p><small>Account management, Atlantica</small></div>
    <div><b>8+</b><p>Live deals in my pipeline, each with a stage, a value and a next step.</p><small>Pipeline, LOGOS Packaging</small></div>
    <div><b>80%</b><p>Less leasing processing time from the MTR Shops leasing website.</p><small>Digital, MTR</small></div>
  </div>
</div></section>

<section class="band mist"><div class="wrap">
  <h2>Explore</h2>
  <div class="dir">
    <a href="about.html"><h3>About</h3><p>Who I am, what I bring and the roles I fit.</p></a>
    <a href="experience.html"><h3>Experience</h3><p>Five Hong Kong companies, from DHL to LOGOS, plus education and skills.</p></a>
    <a href="sales.html"><h3>Sales</h3><p>New business, 8+ live deals, sales numbers and the CRM I built.</p></a>
    <a href="marketing.html"><h3>Marketing</h3><p>Exhibitions, LinkedIn video, email campaigns, websites and brands.</p></a>
    <a href="films.html"><h3>Films</h3><p>Brand films, product launches, explainers and data stories.</p></a>
    <a href="visuals.html"><h3>Posters &amp; visuals</h3><p>Posters, brochures, sales sheets, social posts and campaign graphics.</p></a>
    <a href="data.html"><h3>Data projects</h3><p>Excel, SQL, Python, Power BI and Tableau work.</p></a>
    <a href="tools.html"><h3>Tools I build</h3><p>AI agents that run my outreach, plus free browser tools.</p></a>
  </div>
</div></section>
"""

# ---------- About ----------
bring = [
    ("B2B sales and closing", "Two enterprise deals closed in four months. Contract and rebate terms negotiated directly with customers.", "LOGOS"),
    ("Key accounts and retention", "25+ key accounts managed at LOGOS. Repeat orders and retention up 28% at Atlantica through proactive account care.", "LOGOS, Atlantica"),
    ("Business development and pipeline", "New customers and markets found through import data, LinkedIn, exhibitions and AI research agents I built, all kept in a strong, forecast pipeline.", "LOGOS"),
    ("Marketing and brand", "Company-wide collateral, a brochure series, product launches and input on brand positioning.", "LOGOS"),
    ("Digital and content", "Websites, films, LinkedIn campaigns, A/B testing and campaigns for events with 10,000+ visitors.", "MTR, GREEN Hospitality, LOGOS"),
    ("Sales operations and AI", "CRM, quoting and document systems built in-house, plus AI tools and automated workflows for the team.", "LOGOS"),
    ("Operations and supply chain", "10+ suppliers and 22+ live orders a month coordinated, with shipments, tracking and documents handled end to end.", "Atlantica, DHL"),
    ("Exhibitions and events", "Organised LOGOS at Pet Fair South East Asia 2026 in Bangkok: booth design, contractor and promotion. Also the Saudi Food 2026 report and a 10,000+ visitor event.", "LOGOS, GREEN Hospitality"),
    ("Data and reporting", "Excel, SQL, Python and Power BI analysis, pricing research and performance reviews presented to the CEO.", "LOGOS, MTR, DHL"),
]
about = head("A seller who can also market and build.",
             "I'm Atau, Ata-ur-Rehman: a B2B sales, marketing and business development manager in Hong Kong. I win new accounts, grow existing ones and build the tools and campaigns that make selling easier.") + f"""
<section class="band" style="padding-top:8px"><div class="wrap story">
  <div class="prose summary">
    <h2>Professional summary</h2>
    <p>Commercially minded Sales and Marketing Manager with 4+ years in B2B sales, key account management and marketing in Hong Kong. I win new business and keep it: at LOGOS Packaging I closed two enterprise deals worth 160M units a year within four months, and I look after 25+ key accounts worth 70M+ units a year.</p>
    <p>I'm a hands-on problem solver who brings AI into how a sales team works. I lead AI transformation in sales and marketing at LOGOS: I built AI agents that find and verify new buyers, write personal emails, read the replies and follow up, with every message approved by me before it goes out. When the team needed a better way to work, I taught myself the tools and built it: a company-wide CRM, quotation and document systems, films, email campaigns and ads, much of it built with AI. I'm as comfortable reading data in Excel, SQL and Power BI as I am meeting buyers at an exhibition or presenting to the CEO.</p>
    <p>People describe me as curious, persistent and reliable. I follow up until there's an answer, keep my promises to customers, and bring sales, marketing and the factory together to get orders delivered. I'm always learning the next tool, and I care about using AI safely: people stay in charge and customer data stays protected.</p>
    <h3 class="mt">Key skills</h3>
    <ul class="tags"><li>Key account management</li><li>New business development</li><li>Negotiation</li><li>B2B marketing</li><li>Exhibitions and events</li><li>CRM and sales systems</li><li>Data analysis</li><li>AI transformation</li><li>AI agents and automation</li><li>Prompt engineering</li><li>Claude Code</li></ul>
  </div>  <figure><div class="shot"><img src="{O}123333.jpeg" alt="Hong Kong harbour and skyline at sunset" loading="lazy"></div><figcaption>Based in Hong Kong.</figcaption></figure>
</div>
<div class="wrap"><div class="ledger four">
    <div><b>160M</b><p>Units a year from two enterprise deals closed in my first four months.</p><small>LOGOS Packaging</small></div>
    <div><b>70M+</b><p>Units a year across the 25+ key accounts I manage.</p><small>LOGOS Packaging</small></div>
    <div><b>28%</b><p>Growth in repeat orders through account management.</p><small>Atlantica</small></div>
    <div><b>10,000+</b><p>Visitors to an event I promoted with the Hong Kong Tourism Board.</p><small>GREEN Hospitality</small></div>
</div></div></section>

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
        "Manage 25+ B2B key accounts and keep 8+ live deals moving through the pipeline.",
        "Find new customers and markets through import data, LinkedIn, exhibitions and AI research agents I built.",
        "Organised LOGOS at Pet Fair South East Asia 2026, BITEC Bangkok: designed the booth, worked with the contractor and promoted it.",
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
    <div class="block"><h3>Aspire Leaders Program</h3><p>Harvard University / Aspire Institute, completed December 2026. 40 hours of coursework in leadership, critical thinking and communication.</p><figure class="cert"><button class="zoom" type="button" data-full="assets/certs/aspire.jpg" data-cap="Aspire Leaders Program certificate, December 2026"><img src="assets/certs/aspire.jpg" alt="Aspire Institute certificate: 2026 Aspire Leaders Program, awarded to Ata-ur-Rehman"></button><figcaption>Certificate of completion. Select to enlarge.</figcaption></figure></div>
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
NEWBIZ = [
    ("Research the market", "Import and customs data show which brands buy pouches and where from. I add exhibitor lists from trade shows and searches in LinkedIn Sales Navigator."),
    ("Let AI agents do the first pass", "AI research agents I built on a local model research each company, check it on the web and export qualified leads to Excel, so I start with a list, not a blank page."),
    ("Qualify and prioritise", "Every lead is checked and scored against our ideal customer, so my time goes to buyers who fit and are ready to move."),
    ("Reach out personally", "Personal emails and LinkedIn messages written for each company. A sample is checked before any bulk send, and follow-ups go out on a set rhythm."),
    ("Meet face to face", "Exhibitions are where conversations become deals. I meet buyers at our booth and walk the show to find new ones."),
    ("Keep the pipeline strong", "Every lead, quote and deal sits in the CRM I built, with a forecast I report to the CEO. Won customers join my 25+ key accounts."),
]
PETFAIR = [
    ("Designed the booth", "A 6 m by 4 m open booth, 4.4 m high, with display walls for wet and dry pet food packaging, a screen, product showcase pillars and a meeting area."),
    ("Worked with the contractor", "Briefed the booth builder and worked with them from the design drawings to the finished stand."),
    ("Promoted it", "An email banner for our campaigns to visitor lists, LinkedIn posts and a 60 by 80 cm product showcase board for the stand."),
    ("Worked the show", "Met pet food brands and buyers at Booth 017 and brought the new contacts into the sales pipeline."),
]
PF = "assets/petfair/"
CR = "assets/crm/"
CN = "assets/casanoble/"

PIPE = [
    ("8+ live deals", "Each deal has a stage, an estimated value, a probability and one next action with a date, so nothing waits on memory."),
    ("Stage by stage", "Requirement, technical review, quotation, sample, customer testing, approval and purchase order. I know where every deal is and what moves it on."),
    ("Weekly forecast", "Pipeline value and the deals likely to close, reported to the CEO from the CRM rather than from a spreadsheet."),
    ("Factory in the loop", "Samples, artwork and test results are tracked with the factory team, so customers get answers fast."),
]
CRM_FIX = [
    ("Before: customer details lived in emails, chats and personal spreadsheets.", "Now: one record per customer, with every contact, project, quotation and file."),
    ("Before: nobody could see the whole pipeline without asking each salesperson.", "Now: a live dashboard shows pipeline by stage, value and risk for management."),
    ("Before: quotations were rebuilt by hand in Word and Excel.", "Now: quotations are made from the project in a few clicks, with company terms filled in."),
    ("Before: follow-ups were forgotten when things got busy.", "Now: My Work lists today's tasks, overdue items and meetings for each person."),
    ("Before: leads from outreach were lost in separate files.", "Now: leads are scored, tracked by stage and turned into customers in one step."),
    ("Before: anyone could see or change anything.", "Now: roles and permissions, so sales see their own accounts and managers see everything."),
]

def zoom(src, cap, alt):
    return f'<button class="zoom" type="button" data-full="{src}" data-cap="{escape(cap)}"><img src="{src}" alt="{escape(alt)}" loading="lazy"></button>'

sales = head("Sales", "How I find new customers, look after 25+ key accounts and keep 8+ deals moving, with the numbers and the system behind it.") + f"""
<section class="band ink"><div class="wrap">
  <h2>How I find new business</h2>
  <p class="sub">I manage 25+ key accounts at LOGOS Packaging and keep 8+ deals moving at any time. This is how a stranger becomes a customer.</p>
  <ol class="steps">{"".join(f'<li><h3>{escape(h)}</h3><p>{escape(t)}</p></li>' for h, t in NEWBIZ)}</ol>
</div></section>

<section class="band mist"><div class="wrap">
  <h2>Exhibitions and face-to-face meetings</h2>
  <p class="sub">Email and LinkedIn open the door, but deals are made in person. I represent LOGOS Packaging at trade exhibitions, meet buyers at our booth and walk the show to find new ones. Then I visit customers' offices and factories to move new business forward and grow our key accounts.</p>
  <div class="ledger four">
    <div><b>5+</b><p>Trade exhibitions attended or exhibited at for LOGOS, including Pet Fair South East Asia 2026.</p><small>Exhibitions</small></div>
    <div><b>200+</b><p>New buyer contacts met at exhibitions and added to the pipeline.</p><small>Show leads</small></div>
    <div><b>40+</b><p>Face-to-face meetings with customers and buyers, at shows, offices and factories.</p><small>Meetings</small></div>
    <div><b>10+</b><p>New accounts developed after visits, now in negotiation and product testing.</p><small>Results</small></div>
  </div>
  <div class="actions"><a class="btn" href="marketing.html">See how I organised Pet Fair South East Asia 2026</a></div>
</div></section>
<section class="band"><div class="wrap">
  <h2>Sales in numbers</h2>
  <p class="sub">My results at LOGOS Packaging, in sales and new-business outreach.</p>
  <div class="ledger">
    <div><b>160M</b><p>Units a year from two enterprise deals I closed within four months.</p><small>Deal closing</small></div>
    <div><b>70M+</b><p>Units a year from the 25+ existing key accounts I manage.</p><small>Account management</small></div>
    <div><b>50M+</b><p>Units in my pipeline from new clients, across 8+ live deals.</p><small>Pipeline</small></div>
  </div>
  <div class="ledger">
    <div><b>458+</b><p>New prospects researched and qualified.</p><small>Prospecting</small></div>
    <div><b>15%</b><p>Click-through rate on my email outreach.</p><small>Email CTR</small></div>
    <div><b>18%</b><p>Click-through rate on my LinkedIn outreach.</p><small>LinkedIn CTR</small></div>
  </div></div></section>

<section class="band mist"><div class="wrap">
  <h2>A pipeline that keeps moving</h2>
  <p class="sub">New business only counts when it turns into orders. This is how I keep 8+ deals on track.</p>
  <div class="cols">{"".join(f'<div class="block"><h3>{escape(h)}</h3><p>{escape(t)}</p></div>' for h, t in PIPE)}</div>
</div></section>

<section class="band"><div class="wrap">
  <h2>The CRM I built</h2>
  <p class="sub">LOGOS ran sales from emails and spreadsheets. I designed and built a web CRM for the whole team, refined over 16 versions, in English and Chinese. The screenshots use demo data; real customer data stays private.</p>
  <figure class="mt"><div class="shot">{zoom(CR + "dashboard.jpg", "CRM dashboard: customers, pipeline by stage, meetings and priority tasks", "CRM dashboard with pipeline by stage, today's meetings and priority work")}</div>
    <figcaption>The dashboard: pipeline by stage, confirmed sales, today's meetings and overdue tasks on one screen. Select any screenshot to enlarge it.</figcaption></figure>
  <ul class="fixes">{"".join(f'<li><p class="was">{escape(a)}</p><p class="now">{escape(b)}</p></li>' for a, b in CRM_FIX)}</ul>
  <div class="vis wide">
    <figure><div class="shot">{zoom(CR + "projects.jpg", "Projects: every deal with stage, value, probability and expected order date", "CRM projects list")}</div><figcaption>Projects: every deal with its stage, value and probability</figcaption></figure>
    <figure><div class="shot">{zoom(CR + "leads.jpg", "Leads: scored prospects with source and stage", "CRM leads list")}</div><figcaption>Leads: scored, with source and stage</figcaption></figure>
    <figure><div class="shot">{zoom(CR + "mywork.jpg", "My Work: today's tasks, overdue items and meetings", "CRM My Work page")}</div><figcaption>My Work: today's tasks and meetings</figcaption></figure>
    <figure><div class="shot">{zoom(CR + "reports.jpg", "Reports: pipeline, weighted pipeline and monthly sales", "CRM reports page")}</div><figcaption>Reports: weighted pipeline and monthly sales</figcaption></figure>
  </div>
</div></section>

<section class="band mist"><div class="wrap">
  <h2>Sales systems and AI</h2>
  <p class="sub">The other tools I built for the sales team at LOGOS Packaging.</p>
  <div class="cols">{"".join(f'<div class="block"><h3>{escape(h)}</h3><p>{escape(p)}</p></div>' for h, p in built)}</div>
</div></section>

<section class="wrap">
  <div class="feature"><div><h2>A website that sells</h2><p>An interactive 3D product configurator. Visitors build their product, compare options and ask for a quote, so browsing turns into qualified leads.</p><ul class="tags"><li>Lead generation</li><li>Conversion</li><li>React</li><li>Three.js</li></ul></div>
    <div class="shot"><img src="{M}shot-3d.jpg" alt="3D packaging configurator website with a pouch and format choices" loading="lazy"></div></div>
  <div class="feature"><div><h2>Quotation form</h2><p>A guided customer form that captures every requirement up front, so quotes go out faster.</p></div>
    <div class="shot"><img src="{M}shot-quote.jpg" alt="Step-by-step customer requirement and quotation form" loading="lazy"></div></div>
</section>

<section class="band mist"><div class="wrap">
  <h2>Research and strategy</h2>
  <p class="sub">Market research, pricing analysis, regulation briefs and reports for management and customers.</p>
  <div class="cols">{"".join(f'<div class="block"><h3>{escape(h)}</h3><p>{escape(p)}</p></div>' for h, p in papers)}</div>
</div></section>
"""

marketing = head("Marketing", "Exhibitions, LinkedIn video, email campaigns, websites and a brand I created.") + f"""
<section class="band"><div class="wrap">
  <h2>Pet Fair South East Asia 2026</h2>
  <p class="sub">BITEC, Bangkok, 28 to 30 October 2026, Booth 017. I organised LOGOS Packaging's exhibition from the first sketch to the show floor.</p>
  <div class="feature" style="border-top:0;padding-bottom:16px">
    <div class="cols" style="grid-template-columns:1fr;gap:20px;margin-top:0">{"".join(f'<div class="block"><h3>{escape(h)}</h3><p>{escape(t)}</p></div>' for h, t in PETFAIR)}</div>
    <figure><div class="shot">{zoom(PF + "booth-front.jpg", "Booth 017 design, front view", "3D design of the LOGOS Packaging booth, front view, with display walls for wet and dry pet food packaging")}</div><figcaption>My booth design, front view. Select any image to enlarge it.</figcaption></figure>
  </div>
  <div class="vis tall" style="grid-template-columns:repeat(auto-fill,minmax(240px,1fr))">
    <figure>{zoom(PF + "booth-side.jpg", "Booth design, side view", "Booth design, side view")}<figcaption>Side view</figcaption></figure>
    <figure>{zoom(PF + "booth-back.jpg", "Booth design, rear view", "Booth design, rear view")}<figcaption>Rear view</figcaption></figure>
    <figure>{zoom(PF + "booth-plan.jpg", "Booth floor plan, 6 m by 4 m", "Booth floor plan, 6 m by 4 m")}<figcaption>Floor plan for the contractor</figcaption></figure>
    <figure>{zoom(PF + "showcase-board.jpg", "Product showcase board, 60 by 80 cm", "Sustainable pet packaging showcase board for Booth 017")}<figcaption>Product showcase board</figcaption></figure>
  </div>
  <figure class="mt">{zoom(PF + "email-banner.jpg", "Email banner promoting Booth 017", "Email banner: visit LOGOS at Pet Fair South East Asia, 28 to 30 October 2026, Booth 017")}<figcaption>Email banner for the visitor campaign</figcaption></figure>
</div></section>

<section class="band ink"><div class="wrap">
  <h2>LinkedIn video</h2>
  <p class="sub">I made videos for the LOGOS Packaging LinkedIn page: product launches, pet food and ready-meal stories, explainers and data films. A few of them are below.</p>
  <div class="films">{"".join(film_card(f, t, m) for f, t, m in LI_FILMS[:4])}</div>
  <div class="actions"><a class="btn" href="films.html">See all {len(FILMS) + len(LI_FILMS)} films</a></div>
</div></section>
{{EDM}}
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

<section class="band mist"><div class="wrap">
  <h2>MTR campaign work</h2>
  <p class="sub">First-time offer visuals, emails and a push notification I worked on for MTR Mobile station retail promotions in summer 2023.</p>
  <div class="mtr">{"".join(f'<figure><div class="shot"><img src="{O}{f}" alt="{escape(a)}" loading="lazy"></div><figcaption>{escape(a)}</figcaption></figure>' for f, a in mtr)}</div>
  <figure class="mt" style="max-width:520px"><div class="shot"><img src="{O}Push.png" alt="MTR Mobile push notifications in Chinese and English" loading="lazy"></div><figcaption>Push notifications, Chinese and English</figcaption></figure>
</div></section>
{{ADS}}

<section class="band"><div class="wrap">
  <div class="feature" style="padding-top:0"><div><img src="{CN}logo.svg" alt="Casanoble logo" style="height:44px;width:auto;margin-bottom:18px">
    <h2>Casanoble</h2>
    <p>A made-to-measure furniture brand I created for Atlantica Corporation: the name, the logo, the look and the website. Customers design their own sofa in 3D, see the price change as they go and book a consultation, so the website does the first sales conversation.</p>
    <ul class="tags"><li>Brand creation</li><li>Logo and identity</li><li>Website</li><li>3D configurator</li><li>Lead generation</li></ul></div>
    <div class="shot">{zoom(CN + "configurator.jpg", "Casanoble website: design your sofa in 3D with a live price", "Casanoble website with a 3D sofa designer and live price")}</div></div>
  <div class="cols two">
    <figure><div class="shot">{zoom(CN + "process.jpg", "From floor plan to living room, in four steps", "Casanoble four-step process: consult, design in 3D, handcraft, deliver")}</div><figcaption>The customer journey, in four steps</figcaption></figure>
    <figure><div class="shot">{zoom(CN + "swatches.jpg", "Free fabric swatches", "Casanoble fabric swatches: bouclé, linen, velvet, wool and leather")}</div><figcaption>Free swatches, so customers touch it before they choose</figcaption></figure>
  </div>
</div></section>
"""

# ---------- Films ----------
films = head("Films", "Brand films, product launches, explainers and data stories. I wrote and produced them with AI and video tools.") + f"""
<section class="band ink"><div class="wrap">
  <h2>Films for LOGOS Packaging</h2>
  <p class="sub">Made for a flexible packaging manufacturer. Select a film to play it.</p>
  <div class="films">{"".join(film_card(f, t, m) for f, t, m, k in FILMS if k == "work")}</div>
</div></section>
<section class="band"><div class="wrap">
  <h2>LinkedIn videos</h2>
  <p class="sub">Product, pet food, ready-meal and sustainability videos I made for the LOGOS Packaging LinkedIn page, newest first.</p>
  <div class="films">{"".join(film_card(f, t, m) for f, t, m in LI_FILMS)}</div>
</div></section>
{PLAYER}
"""

# ---------- Posters & visuals ----------
P = "assets/posters/"
VIS = [
    ("Mono PE spout pouch, PPWR and SB 54", "Pack artwork for the LOGOS Packaging recyclable spout pouch, with a compliance summary for Europe and California on the back.", "tall", [
        (P + "spout-ppwr-front.jpg", "Mono PE spout pouch, front"),
        (P + "spout-ppwr-back.jpg", "Mono PE spout pouch, back"),
    ]),
    ("Exhibition: Pet Fair South East Asia 2026", "My booth design and promotion for LOGOS Packaging at BITEC, Bangkok, Booth 017.", "wide", [
        ("assets/petfair/booth-front.jpg", "Booth design, front view"),
        ("assets/petfair/booth-side.jpg", "Booth design, side view"),
        ("assets/petfair/booth-back.jpg", "Booth design, rear view"),
        ("assets/petfair/booth-plan.jpg", "Booth floor plan, 6 m by 4 m"),
        ("assets/petfair/booth-elevation.jpg", "Booth front elevation"),
        ("assets/petfair/booth-section.jpg", "Booth side elevation"),
        ("assets/petfair/showcase-board.jpg", "Product showcase board, 60 by 80 cm"),
        ("assets/petfair/email-banner.jpg", "Email banner promoting Booth 017"),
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
]
LIGHTBOX = """
<dialog class="lightbox" id="lightbox" aria-label="Image viewer">
  <div class="player-top"><h3>Image</h3><button class="close" type="button">Close</button></div>
  <img src="" alt="">
</dialog>
"""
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
     "I sell for exactly the kind of company that exhibits at packaging shows: a packaging manufacturer. I find new business through import data, LinkedIn, exhibitor lists and AI research agents I built, then score and qualify each lead before I reach out."),
    ("Key accounts and cross-selling",
     "I manage 25+ key accounts at LOGOS and look for the next product each customer can use. At Atlantica I grew repeat orders and client retention by 28%."),
    ("The full exhibitor lifecycle",
     "I run outreach from first contact to signed deal: researched prospects, personal emails, planned follow-ups and negotiation, then onboarding and account care after the sale."),
    ("Representing the brand at industry events",
     "I organised LOGOS Packaging's exhibition at Pet Fair South East Asia 2026 in Bangkok: I designed the booth, worked with the contractor and promoted it to visitors. I also wrote the Saudi Food 2026 trade-show report and helped deliver a Hong Kong Tourism Board event with 10,000+ visitors."),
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
    <p class="lede">I'm Ata-ur-Rehman, Sales and Marketing Manager at LOGOS Packaging in Hong Kong. I know the exhibitor's side of the booth: what a packaging supplier needs from a show, how it decides to buy, and how it measures the return. I've designed and run a booth at Pet Fair South East Asia myself. In my first four months I closed <strong class="hl draw">two enterprise deals worth 160 million units a year</strong>.</p>
    <div class="actions"><a class="btn" href="mailto:{EMAIL}?subject=Sales%20Manager%2C%20Asia%20Pacific">Email me</a><a class="btn light" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a class="btn light" href="experience.html">Full experience</a></div>
  </div>
</section>

<section class="band ink"><div class="wrap">
  <h2>Results that match the brief</h2>
  <div class="ledger" style="border-top-color:#fff">
    <div><b>160M+</b><p>Annual packaging units across two enterprise deals, closed within four months.</p><small style="color:#b8c4d6">Revenue generation</small></div>
    <div><b>28%</b><p>More repeat orders and higher client retention.</p><small style="color:#b8c4d6">Key account management</small></div>
    <div><b>25+</b><p>Key accounts I manage at LOGOS, alongside a strong new-business pipeline.</p><small style="color:#b8c4d6">Account management</small></div>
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
    <figure><div class="shot"><img src="assets/petfair/booth-front.jpg" alt="My booth design for LOGOS at Pet Fair South East Asia 2026" loading="lazy"></div><figcaption>My booth design, Pet Fair South East Asia 2026</figcaption></figure>
    <figure><div class="shot"><img src="assets/posters/mono-pp-sales-sheet-1.jpg" alt="Mono PP retort pouch product sheet" loading="lazy"></div><figcaption>Product sheet for a launch</figcaption></figure>
    <figure><div class="shot"><img src="{M}brochure-1.jpg" alt="Company profile brochure" loading="lazy"></div><figcaption>Company brochure series</figcaption></figure>
  </div>
  <div class="actions"><a class="btn light" href="sales.html">Sales work</a><a class="btn light" href="marketing.html">Marketing work</a><a class="btn light" href="films.html">Launch films</a></div>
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
    ("cienema.jpeg", "Market entry with data", "Uses data to guide a company's entry into the film industry.", []),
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

# ---------- Tools I build ----------
AGENT_FLOW = [
    ("Find", "The agent searches import shipment data and LinkedIn Sales Navigator for companies that already buy pouches."),
    ("Check", "It removes anyone who is a customer, already contacted, bounced, replied or on the do-not-contact list."),
    ("Verify", "It checks each company on the web and confirms the person still works there in a buying or packaging role."),
    ("Write", "It finds the buyer's email and writes a personal first message for each lead."),
    ("Approve", "It sends me a sample from my own Outlook. Nothing goes out until I approve it."),
    ("Send and log", "Emails go one by one with my signature. Every send is logged in the tracker and the KPI report."),
    ("Read replies", "It reads replies, cleans bounced addresses, logs each answer and stops chasing anyone who replied."),
    ("Follow up", "After 5 days without a reply it prepares a follow-up, and the same sample and approval step starts again."),
]
AGENTS = [
    ("Lead finder", "Finds 20 new pouch buyers per run from trade data, verifies them on the web, finds the right email and writes the drafts.", "Trade data, web search, Excel"),
    ("Follow-up agent", "Cleans bounces, logs new replies, marks who is due for a follow-up after 5 days and sends after my approval.", "Outlook, Python, Excel"),
    ("LinkedIn outreach agent", "Finds companies in Sales Navigator, checks the person and their role, and sends approved messages with a log of each one.", "Sales Navigator, Excel"),
    ("Email sender", "Sends mail-merge emails from an Excel list, one person at a time, with my Outlook signature. It checks for bad and duplicate addresses first.", "Outlook, Python"),
    ("Email campaign agent", "Builds HubSpot email campaigns for one segment at a time and reports open, click and bounce rates afterwards.", "HubSpot"),
]
AGENTS_HTML = f"""
<section class="band ink"><div class="wrap">
  <h2>AI agents for outreach</h2>
  <p class="sub">I built a set of AI agents with Claude Code and Python that run my B2B outreach at LOGOS Packaging from start to finish: finding buyers, writing to them, reading their replies and following up. They do the repetitive work. I check and approve every message before it goes out.</p>
  <ol class="steps">{"".join(f'<li><h3>{escape(h)}</h3><p>{escape(t)}</p></li>' for h, t in AGENT_FLOW)}</ol>
</div></section>
<section class="band"><div class="wrap">
  <h2>The agents</h2>
  <p class="sub">Each agent does one job and hands over to the next. Customer data stays on my computer and in the company's own systems.</p>
  <ul class="tags"><li>Claude Code</li><li>AI agents</li><li>Python</li><li>Outlook automation</li><li>Excel</li><li>HubSpot</li><li>LinkedIn Sales Navigator</li></ul>
  <div class="tools">{"".join(f'<div class="tool agent"><h3>{escape(n)}</h3><p>{escape(d)}</p><div class="links" style="font-weight:400;color:var(--sub);white-space:normal">{escape(u)}</div></div>' for n, d, u in AGENTS)}</div>
</div></section>
"""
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
tools = head("Tools I build", "AI agents that run my outreach, and free browser tools for sales, packaging and everyday life.") + AGENTS_HTML + f'<section class="wrap"><h2 style="margin-top:56px">Free browser tools</h2><p class="sub">Open source on GitHub. No sign-up, and your data stays on your device.</p></section>' + "".join(
    f'<section class="band{"" if i % 2 else " mist"}"><div class="wrap"><h2>{escape(g)}</h2><p class="sub">{escape(gd)}</p><div class="tools">'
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

EDMS = [
    ("edm-cylinder-offer", "Offer email to new prospects", "We'll cover 20% of your cylinder cost"),
    ("edm-pet-food", "Pet food brands", "A recyclable retort pouch for wet pet food"),
    ("edm-ready-meals", "Ready meals and seafood", "Heat it in the pouch. No piercing needed."),
    ("edm-ppwr", "Europe and Turkey", "Is your packaging ready for PPWR?"),
    ("edm-rnd", "Decision makers and R&D", "Retort without foil: how our Mono PP structure works"),
    ("edm-apac", "Asia Pacific", "From print to pouch, under one roof"),
]
GADS = [
    ("g1-search", "Search ad", "Desktop search: Mono PP retort pouch, with sitelinks"),
    ("g2-search-mobile", "Mobile search ad", "Stand-up pouches, with image and callouts"),
]
MADS = [
    ("m1-facebook-feed", "Facebook feed ad", "Recyclable retort pouch for wet pet food"),
    ("m2-instagram-feed", "Instagram feed ad", "Microwave self-venting pouch"),
    ("m3-instagram-story", "Instagram story ad", "Mono PP stand-up pouches"),
    ("m4-facebook-carousel", "Facebook carousel ad", "Flat bottom, spout and stand-up pouches"),
    ("m5-lead-ad", "Facebook lead ad", "Instant form to book a packaging review"),
]
def adgrid(rows):
    return "".join(f'<figure><button class="zoom" type="button" data-full="assets/ads/{s}.jpg" data-cap="{escape(t)}: {escape(d)}"><img src="assets/ads/{s}.jpg" alt="{escape(t)}: {escape(d)}" loading="lazy"></button><figcaption><b>{escape(t)}</b><br>{escape(d)}</figcaption></figure>' for s, t, d in rows)
ADS = f"""
<section class="band"><div class="wrap">
  <h2>Google and Meta ads</h2>
  <p class="sub">I plan, build and run paid campaigns on Google Ads and Meta for a flexible packaging manufacturer. Search ads catch buyers who are already looking for a pouch supplier. Social ads keep the brand in front of buyers in pet food, ready meals, coffee and baby food. Every ad leads to one clear action, such as a sample, a quote or a packaging review, and the leads go straight into the sales pipeline. Brand names are blurred.</p>
  <ul class="tags"><li>Google Ads</li><li>Meta Ads Manager</li><li>Search ads</li><li>Social ads</li><li>Lead ads</li><li>Audience targeting</li><li>Ad creative</li></ul>
  <h3 class="mt">Google Ads</h3>
  <div class="edms ads">{adgrid(GADS)}</div>
  <h3 class="mt">Meta: Facebook and Instagram</h3>
  <div class="edms ads">{adgrid(MADS)}</div>
</div></section>
"""
EDM = f"""
<section class="band mist"><div class="wrap">
  <h2>Email campaigns in HubSpot</h2>
  <p class="sub">I plan and build LOGOS Packaging's EDMs in HubSpot. Contacts are split into self-updating segments by market and industry, and each email speaks to one segment's real problem, with one idea and one button. These six are from December 2026, including a time-limited offer to new prospects that is claimed by simply replying and backed by a wall of the brands we already pack for.</p>
  <ul class="tags"><li>HubSpot</li><li>Segmentation</li><li>Email design</li><li>Copywriting</li><li>Personalisation</li></ul>
  <div class="edms six">{"".join(f'<figure><button class="zoom" type="button" data-full="assets/edm/{s}.jpg" data-cap="{escape(t)}"><img src="assets/edm/{s}.jpg" alt="EDM: {escape(t)}" loading="lazy"></button><figcaption><b>{escape(a)}</b><br>{escape(t)}</figcaption></figure>' for s, a, t in EDMS)}</div>
</div></section>
"""

CONTENT = {
    "index.html": ("Home", "Ata-ur-Rehman (Atau): B2B sales, business development and marketing in Hong Kong.", home),
    "about.html": ("About", "About Ata-ur-Rehman: background, strengths, roles and leadership.", about),
    "experience.html": ("Experience", "Work history, campaign work, skills and education.", experience + LIGHTBOX),
    "sales.html": ("Sales", "New business, sales numbers, an 8+ deal pipeline and the CRM I built.", sales + LIGHTBOX),
    "marketing.html": ("Marketing", "Exhibitions, LinkedIn video, email campaigns, websites and the Casanoble brand.", marketing.replace("{EDM}", EDM).replace("{ADS}", ADS) + LIGHTBOX + PLAYER),
    "films.html": ("Films", "Brand films, product launches, explainers and data stories.", films),
    "visuals.html": ("Posters & visuals", "Posters, brochures, sales sheets, social posts, campaign graphics and dashboards.", visuals),
    "data.html": ("Data projects", "Excel, SQL, Python, Power BI and Tableau projects.", data),
    "tools.html": ("Tools I build", "AI agents for lead finding, outreach and follow-up, plus free browser tools.", tools),
    "contact.html": ("Contact", "Contact Ata-ur-Rehman.", contact),
    "infopro-digital.html": ("Sales Manager, Asia Pacific", "Ata-ur-Rehman's application for Sales Manager, Asia Pacific, MakeUp in and LUXE PACK.", apply),
}

(OUT / "work.html").write_text('<!doctype html><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=sales.html"><link rel="canonical" href="sales.html"><p>This page is now <a href="sales.html">Sales</a> and <a href="marketing.html">Marketing</a>.</p>', encoding="utf-8")

for f, (t, d, b) in CONTENT.items():
    (OUT / f).write_text(layout(f, t, d, b), encoding="utf-8")
    print("wrote", f)
