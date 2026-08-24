#!/usr/bin/env python3
"""Generate static HTML pages for the Mike's Tire & Auto Center demo."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PHONE = "+15415932554"
PHONE_DISP = "(541) 593-2554"
TEL = f"tel:{PHONE}"
ADDR = "56841 Venture Ln, Sunriver, OR 97707"
DIR_URL = (
    "https://www.google.com/maps/dir/?api=1"
    "&destination=56841+Venture+Ln+Sunriver+OR+97707"
)
MAP_EMBED = (
    "https://maps.google.com/maps?q=56841+Venture+Ln+Sunriver+OR+97707&output=embed"
)
FONTS = (
    "https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700"
    "&amp;family=Source+Sans+3:wght@400;600;700;800&amp;display=swap"
)

NAV = [
    ("index.html", "Home"),
    ("services.html", "Services"),
    ("about.html", "About"),
    ("reviews.html", "Reviews"),
    ("areas.html", "Areas"),
    ("contact.html", "Contact"),
]


def nav_html(active):
    items = []
    for href, label in NAV:
        cls = ' class="is-active"' if href == active else ""
        items.append(f'        <a href="{href}"{cls}>{label}</a>')
    return "\n".join(items)


def chrome(title, description, active, body, extra_head="", page_class=""):
    cls = f' class="{page_class}"' if page_class else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#14261f">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="assets/hero.jpg">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS}" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
{extra_head}</head>
<body{cls}>
  <a class="skip-link" href="#main">Skip to content</a>
  <div class="demo-banner">Demo rebuild — not the live shop site. Form does not email the shop.</div>
  <div class="util-bar">
    <div class="wrap">
      <span>Sunriver, OR · since 1983 · NAPA Auto Care</span>
      <span>Mon–Thu 8–5 · Fri 8–noon</span>
      <a href="{TEL}">{PHONE_DISP}</a>
    </div>
  </div>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="logo" href="index.html">
        <img src="assets/logo.svg" alt="">
        <span class="logo-text">
          <strong>Mike’s Tire</strong>
          <span>Auto Center · Sunriver</span>
        </span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav id="site-nav" class="site-nav" aria-label="Primary">
{nav_html(active)}
      </nav>
      <a class="btn btn-call" href="{TEL}">Call {PHONE_DISP}</a>
    </div>
  </header>
  <main id="main">
{body}
  </main>
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <h3>Mike’s Tire &amp; Auto Center</h3>
        <p>56841 Venture Ln<br>Sunriver, OR 97707<br>P.O. Box 3618</p>
        <p><a href="{TEL}">{PHONE_DISP}</a></p>
        <p>Mon–Thu 8:00 AM – 5:00 PM<br>Friday 8:00 AM – 12:00 PM<br>Saturday–Sunday closed</p>
      </div>
      <div>
        <h3>Visit</h3>
        <ul>
          <li><a href="{TEL}">Call the shop</a></li>
          <li><a href="{DIR_URL}" target="_blank" rel="noopener">Directions</a></li>
          <li><a href="contact.html">Contact / request</a></li>
          <li><a href="services.html">Services</a></li>
          <li><a href="reviews.html">Reviews</a></li>
        </ul>
      </div>
      <div>
        <h3>Areas</h3>
        <ul>
          <li><a href="index.html">Sunriver</a></li>
          <li><a href="bend.html">Bend</a></li>
          <li><a href="la-pine.html">La Pine</a></li>
          <li><a href="bachelor.html">Bachelor</a></li>
          <li><a href="privacy.html">Privacy</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap">
      <p class="fine">Demo brochure for conversion review. © <span data-year></span> Mike’s Tire &amp; Auto Center — facts taken from the public live site.</p>
    </div>
  </footer>
  <nav class="mobile-cta" aria-label="Phone actions">
    <a href="{TEL}">Call</a>
    <a class="secondary" href="{DIR_URL}" target="_blank" rel="noopener">Directions</a>
    <a class="secondary" href="contact.html">Contact</a>
  </nav>
  <script src="js/main.js"></script>
</body>
</html>
"""


SCHEMA = r"""  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": ["AutoRepair", "TireShop"],
    "name": "Mike's Tire & Auto Center",
    "description": "Independent tire and auto repair shop in Sunriver, Oregon, serving Sunriver, Bend, La Pine, and Bachelor since 1983.",
    "url": "https://www.mikestireandautosunriver.com/",
    "telephone": "+15415932554",
    "image": "assets/hero.jpg",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "56841 Venture Ln",
      "addressLocality": "Sunriver",
      "addressRegion": "OR",
      "postalCode": "97707",
      "addressCountry": "US"
    },
    "openingHoursSpecification": [
      {
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"],
        "opens": "08:00",
        "closes": "17:00"
      },
      {
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": "Friday",
        "opens": "08:00",
        "closes": "12:00"
      }
    ],
    "areaServed": ["Sunriver", "Bend", "La Pine", "Bachelor"]
  }
  </script>
"""

HOME = f"""    <section class="hero">
      <img class="hero-bg" src="assets/hero.jpg" alt="Independent two-bay shop in ponderosa country with Cascade peaks beyond">
      <div class="hero-overlay"></div>
      <div class="wrap hero-copy">
        <p class="kicker">56841 Venture Ln · Sunriver, OR</p>
        <h1>Tires, brakes, and honest repair for Sunriver.</h1>
        <p>Mike’s Tire &amp; Auto Center — NAPA Auto Care since 1983. Tap to call. Friday closes at noon.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
          <a class="btn btn-ghost" href="{DIR_URL}" target="_blank" rel="noopener">Directions</a>
          <a class="btn btn-ghost" href="contact.html">Contact</a>
        </div>
      </div>
    </section>

    <div class="wrap">
      <ul class="chips" aria-label="Quick facts">
        <li><strong>1983</strong><span>in Sunriver</span></li>
        <li><strong>Mon–Thu</strong><span>8am–5pm</span></li>
        <li><strong>Friday</strong><span>8am–noon</span></li>
        <li class="phone-chip"><strong><a href="{TEL}">{PHONE_DISP}</a></strong><span>tap to call</span></li>
      </ul>
    </div>

    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">What we do</p>
          <h2>Full-service shop. Tires through drivetrain.</h2>
          <p>Live site copy: most maintenance can be finished while you wait. Many A/C, brake, and transmission jobs are done the same day. Estimate first — no hidden costs.</p>
        </div>
        <div class="svc-grid">
          <a class="svc" href="services.html#tires">
            <img src="assets/tires.jpg" alt="Winter and all-season tires in a shop rack">
            <div>
              <h3>Tires</h3>
              <p>New tires, repair, rotation, balance, inspection.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="services.html#brakes">
            <img src="assets/brakes.jpg" alt="Brake caliper and rotor on a lift">
            <div>
              <h3>Brakes</h3>
              <p>Pads, rotors, fluid, ABS, calipers.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="services.html#maintenance">
            <img src="assets/oil.jpg" alt="Oil change on a lift">
            <div>
              <h3>Car &amp; truck care</h3>
              <p>Oil, 30/60/90K, belts, hoses, check-engine.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="services.html#alignment">
            <img src="assets/alignment.jpg" alt="Vehicle on an alignment rack">
            <div>
              <h3>Alignment</h3>
              <p>Factory-spec alignment for even tire wear.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="services.html#fourby">
            <img src="assets/fourby.jpg" alt="4x4 pickup on a shop rack">
            <div>
              <h3>4x4 / AWD</h3>
              <p>Transfer cases, diffs, hubs, drivelines.</p>
            </div>
            <span class="go">Open</span>
          </a>
          <a class="svc" href="services.html#ac">
            <img src="assets/ac.jpg" alt="Automotive A/C gauges and hoses">
            <div>
              <h3>A/C &amp; cooling</h3>
              <p>Recharge, compressor, condenser, evaporator.</p>
            </div>
            <span class="go">Open</span>
          </a>
        </div>
        <p class="cta-row"><a class="btn btn-outline" href="services.html">All services</a></p>
      </div>
    </section>

    <section class="section alt">
      <div class="wrap split">
        <div>
          <p class="eyebrow">The shop</p>
          <h2>Trust, honesty, and a written estimate.</h2>
          <p>Mike’s Tire &amp; Auto Center promises to exceed expectations on every repair and maintenance job. Service advisors walk you from headlights to taillights. Certified mechanics handle domestic and import vehicles of all makes and models — including hybrids and EVs.</p>
          <p>They stand behind the work. The live guarantee page publishes a 12-month / 12,000-mile Confidence Plus warranty. Call to confirm what applies to your job.</p>
          <div class="badge-row">
            <span class="badge">NAPA Auto Care</span>
            <span class="badge">Since 1983</span>
            <span class="badge">Domestic &amp; import</span>
            <span class="badge">Hybrids &amp; EV</span>
          </div>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
            <a class="btn btn-outline" href="about.html">About the shop</a>
          </div>
        </div>
        <img src="assets/shop.jpg" alt="Working shop bay with vehicles on lifts">
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">Service areas</p>
          <h2>Sunriver shop. Bend, La Pine, Bachelor too.</h2>
          <p>The live site lists these communities. If you’re on the Cascade Lakes Highway or coming off Bachelor, this is the Venture Lane shop near the Shell.</p>
        </div>
        <ul class="area-grid">
          <li><a href="index.html"><strong>Sunriver</strong><span>Home shop</span></a></li>
          <li><a href="bend.html"><strong>Bend</strong><span>South of town</span></a></li>
          <li><a href="la-pine.html"><strong>La Pine</strong><span>Down 97</span></a></li>
          <li><a href="bachelor.html"><strong>Bachelor</strong><span>Mountain traffic</span></a></li>
        </ul>
      </div>
    </section>

    <section class="section alt">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">From the live site</p>
          <h2>What customers wrote.</h2>
          <p>Quoted from mikestireandautosunriver.com. No invented ratings.</p>
        </div>
        <div class="quotes">
          <blockquote class="quote">
            <p>“We had our wheel bearings go out while visiting family from out of town. Mikes auto repair was able to diagnose and repair the issue in one day… they were quick, friendly and did excellent work.”</p>
            <footer>Nolan Brough · 05/21/2025</footer>
          </blockquote>
          <blockquote class="quote">
            <p>“Everyone is so friendly. Like a typical small town attitude. Love it.”</p>
            <footer>Sylvia Moore · 03/27/2025</footer>
          </blockquote>
          <blockquote class="quote">
            <p>“Within an hour, they diagnosed the issue — our rear brakes needed to be replaced. Even though they closed at 12:30 on Friday, they went above and beyond… online payment and a lockbox for key pickup.”</p>
            <footer>Felicia Daniel · 02/13/2025</footer>
          </blockquote>
          <blockquote class="quote">
            <p>“They gave me an estimate for a repair and I agreed, but was given a call to say it more of a minor repair and the car is fixed. Long story short, it saved me almost $1,000.”</p>
            <footer>Cory Edwards · 01/28/2025</footer>
          </blockquote>
        </div>
        <p class="cta-row"><a class="btn btn-outline" href="reviews.html">More reviews</a></p>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">Hours &amp; map</p>
          <h2>Venture Lane, then tap for directions.</h2>
          <ul class="hours-rows" aria-label="Hours">
            <li><span>Monday</span><strong>8:00 AM – 5:00 PM</strong></li>
            <li><span>Tuesday</span><strong>8:00 AM – 5:00 PM</strong></li>
            <li><span>Wednesday</span><strong>8:00 AM – 5:00 PM</strong></li>
            <li><span>Thursday</span><strong>8:00 AM – 5:00 PM</strong></li>
            <li><span>Friday</span><strong>8:00 AM – 12:00 PM</strong></li>
            <li><span>Saturday</span><strong class="closed">Closed</strong></li>
            <li><span>Sunday</span><strong class="closed">Closed</strong></li>
          </ul>
          <p>56841 Venture Ln, Sunriver, OR 97707 · P.O. Box 3618</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
            <a class="btn btn-outline" href="{DIR_URL}" target="_blank" rel="noopener">Directions</a>
          </div>
        </div>
        <div class="map-wrap">
          <img class="map-photo" src="assets/hero.jpg" alt="Shop in ponderosa country near Venture Lane">
          <a class="map-go" href="{DIR_URL}" target="_blank" rel="noopener">Get directions · 56841 Venture Ln</a>
        </div>
      </div>
    </section>
"""

SERVICES = f"""    <section class="page-hero">
      <img src="assets/shop.jpg" alt="Shop bay with vehicles on lifts">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Repair &amp; maintenance</p>
        <h1>What the Sunriver shop actually lists.</h1>
        <p>Full-service preventive maintenance and auto repair since 1983. Call <a href="{TEL}">{PHONE_DISP}</a>.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <p>The live site is a NAPA Auto Care Center and says factory-scheduled maintenance can be done here while keeping a new-car warranty. Domestic, import, 4x4, hybrid, and EV. Estimate before work starts.</p>
        <div class="badge-row">
          <span class="badge">While-you-wait maintenance</span>
          <span class="badge">Same-day A/C, brakes, trans (many jobs)</span>
          <span class="badge">Written estimate</span>
        </div>

        <article class="service-block" id="tires">
          <img src="assets/tires.jpg" alt="Studded winter tire in a shop">
          <div>
            <h3>Tires</h3>
            <p>New tires, balancing, inspection, puncture repair, rotation (typically every 5,000–8,000 miles), and wheel alignment. Preferred brands listed on the live tire page: Cooper, Firestone, Goodyear, Hankook, Michelin. Most major brands available. Winter traction matters in Sunriver — ask when you call.</p>
          </div>
        </article>
        <article class="service-block" id="brakes">
          <img src="assets/brakes.jpg" alt="Brake service">
          <div>
            <h3>Brakes</h3>
            <p>ABS diagnosis, brake fluid flushes, hoses, pad and shoe replacement, calipers, rotor resurfacing. Squeal, grind, vibration, or a brake warning light — bring it in.</p>
          </div>
        </article>
        <article class="service-block" id="maintenance">
          <img src="assets/oil.jpg" alt="Oil and filter service">
          <div>
            <h3>Car &amp; truck care</h3>
            <p>30/60/90K mileage service, oil / lube / filter, belts, hoses, cabin and engine air filters, factory scheduled maintenance for gas and diesel, check-engine diagnostics.</p>
          </div>
        </article>
        <article class="service-block" id="alignment">
          <img src="assets/alignment.jpg" alt="Alignment rack">
          <div>
            <h3>Alignment</h3>
            <p>Suspension and steering geometry set to factory specs for even tire wear, handling, and fuel use. Common after potholes and winter roads.</p>
          </div>
        </article>
        <article class="service-block" id="fourby">
          <img src="assets/fourby.jpg" alt="4x4 on a rack">
          <div>
            <h3>4x4 and AWD</h3>
            <p>Alignment, differentials, driveline, hubs/seals/studs, transfer cases, transmissions, wheel bearings. Built for Bachelor and forest roads, not just pavement.</p>
          </div>
        </article>
        <article class="service-block" id="ac">
          <img src="assets/ac.jpg" alt="A/C gauges">
          <div>
            <h3>A/C and heating</h3>
            <p>Freon recharge, compressor, condenser, evaporator, thermal expansion valve / orifice tube. Weak airflow, mold smell, or water on the driver’s foot are listed as warning signs.</p>
          </div>
        </article>
        <article class="service-block" id="electrical">
          <img src="assets/electrical.jpg" alt="Battery and electrical work">
          <div>
            <h3>Electrical, electronics, engine &amp; transmission</h3>
            <p>Electrical and electronic service, engine maintenance, engine overhaul/replacement, and transmission repair are all listed on the live service index. Hybrids and EVs: diagnostic testing, electric drivetrain, regenerative braking, battery and charging systems.</p>
          </div>
        </article>
        <article class="service-block">
          <img src="assets/shop.jpg" alt="Shop interior">
          <div>
            <h3>Makes they list</h3>
            <p>Asian and domestic vehicles, plus dedicated live pages for Acura through Toyota and others. If your car isn’t named here, call — they service all makes and models on the public copy.</p>
          </div>
        </article>

        <div class="cta-row">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
          <a class="btn btn-outline" href="contact.html">Request a visit</a>
        </div>
      </div>
    </section>
"""

ABOUT = f"""    <section class="page-hero">
      <img src="assets/hero.jpg" alt="Central Oregon shop with pines and mountains">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Our shop</p>
        <h1>Sunriver’s independent tire and auto shop since 1983.</h1>
        <p>56841 Venture Ln · <a href="{TEL}">{PHONE_DISP}</a></p>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">Mission (live copy)</p>
          <h2>Trust, honesty, and exceptional service — every day. We Promise.</h2>
          <p>Mike’s Tire &amp; Auto Center promises to exceed customer expectations with every automotive repair and maintenance service. Highly trained service advisors keep a family vehicle safe from headlights to taillights.</p>
          <p>It is a full-service preventive maintenance and auto repair center in Sunriver, OR 97707, specializing in 4x4, A/C, alignment, Asian and domestic vehicles, brakes, car and truck care, electric/hybrid, electrical, and electronics — since 1983.</p>
          <p>They use current diagnostics, offer alternatives, and guarantee the work. NAPA Auto Care Center is displayed on the homepage. Partner marks on the live site include ASE, Jasper, NAPA, Mitchell1, BG Products, Interstate Batteries, Sunriver Chamber of Commerce, Firestone, Goodyear, Michelin, and Hankook.</p>
          <div class="badge-row">
            <span class="badge">NAPA Auto Care</span>
            <span class="badge">Sunriver Chamber</span>
            <span class="badge">12 mo / 12k mi warranty listed</span>
          </div>
        </div>
        <img src="assets/shop.jpg" alt="Lift bays inside the shop">
      </div>
    </section>

    <section class="section alt">
      <div class="wrap">
        <p class="eyebrow">How they work</p>
        <h2>Clear estimate. Then the work.</h2>
        <ul class="tight-list">
          <li>Easy-to-understand estimate before any service begins.</li>
          <li>Options to keep costs down, or upgrades if you want them.</li>
          <li>Most maintenance while you wait; many A/C, brake, and transmission jobs that day.</li>
          <li>Customers on the live review page mention online billing and a lockbox for key pickup — call to confirm how pickup works on your day.</li>
        </ul>
        <p>No public email address is printed on the live site. Call or use the contact form.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
          <a class="btn btn-outline" href="contact.html">Contact</a>
        </div>
      </div>
    </section>
"""

REVIEWS = f"""    <section class="page-hero">
      <img src="assets/tires.jpg" alt="Tires in the shop">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Printed on the live site</p>
        <h1>Reviews from mikestireandautosunriver.com</h1>
        <p>Quoted as published. No star ratings added.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap quotes">
        <blockquote class="quote">
          <p>“We had our wheel bearings go out while visiting family from out of town. Mikes auto repair was able to diagnose and repair the issue in one day, allowing us to head home when planned. Our quote was more expensive than we thought it would be, but Mike's worked with us on the parts used to help bring down the cost. Overall, they were quick, friendly and did excellent work. Can't ask for much more!”</p>
          <footer>Nolan Brough · 05/21/2025</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“Everyone is so friendly. Like a typical small town attitude. Love it.”</p>
          <footer>Sylvia Moore · 03/27/2025</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“Mike's Tire &amp; Auto Center literally saved us! After a long six-hour drive to Sunriver, we immediately noticed a burning smell and found our rear rims were extremely hot… Within an hour, they diagnosed the issue — our rear brakes needed to be replaced. Even though they closed at 12:30 on Friday, they went above and beyond to get the job done before closing. They even made it super convenient for us by allowing online payment and providing a lockbox for key pickup.”</p>
          <footer>Felicia Daniel · 02/13/2025</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“Mike's Tire and Auto are by far the most trustworthy auto repair I've gone to in 35 years. They gave me an estimate for a repair and I agreed, but was given a call to say it more of a minor repair and the car is fixed. Long story short, it saved me almost $1,000.”</p>
          <footer>Cory Edwards · 01/28/2025</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“Friendly staff, and always helpful. Had got winter tires swapped, and oils changes, water pump replaced here. Many services and convenient location for the people living in the forest.”</p>
          <footer>Arlys Adventures · 01/07/2025</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“Les Schwab failed to resolve front end vibration. I had Mikes analyze issue and they fixed problem. Always easy to make an appointment at Mikes and typically work is done in less time and cost then original estimate.”</p>
          <footer>Dan Burkhalter · 12/09/2024</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“Thank you so much for fantastic service on our Volvo. I wish we had tried your service sooner, but now we are committed customers. We tried a Bend business that is touted as Best Auto Repair in Central Oregon, but found that sometimes the BEST is right in the neighborhood.”</p>
          <footer>Robert Gamble · 09/01/2024</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“Heading back from the mountain we got a tire light indicator and needed a fix. Stopped near the Shell and was told about Mike's. We were greeted and they got our car in right away. We walked over for lunch and Josie K's and our car was ready to go when we finished eating.”</p>
          <footer>Kevin Hay · 02/01/2024</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“I live in Lapine. I have tried the local tire shops in town and they try to up sell me to the max. I went to Mike's for an alignment. They were honest and told I needed a new steering rack… They rotated my tires for no charge.”</p>
          <footer>Chris Timmermann · 04/28/2022</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“I've been going to Mike's since Mike opened it back in the late '80's early 90's, whenever it opened. Ty is the owner now and I trust Ty and his crew to take care of all my vehicles.”</p>
          <footer>Brad Slate · 05/03/2022</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“I find no need to drive into Bend from Sunriver for anything automotive.”</p>
          <footer>Kevin Gilmartin · 01/23/2023</footer>
        </blockquote>
        <blockquote class="quote">
          <p>“Qualified friendly service, I was in and out same day and they offer a nation wide warranty on the parts and the repair as a NAPA Auto care center!”</p>
          <footer>Dave Beam · 05/30/2021</footer>
        </blockquote>
      </div>
      <div class="wrap">
        <p class="cta-row">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
          <a class="btn btn-outline" href="contact.html">Contact</a>
        </p>
      </div>
    </section>
"""

CONTACT = f"""    <section class="page-hero">
      <img src="assets/hero.jpg" alt="Shop exterior in pine country">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Call, map, or write</p>
        <h1>Tap to call. Then come by Venture Lane.</h1>
        <p><a href="{TEL}">{PHONE_DISP}</a> · {ADDR}</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <p class="eyebrow">Shop</p>
          <h2>Mike’s Tire &amp; Auto Center</h2>
          <ul class="nap">
            <li><span>Phone</span><strong><a href="{TEL}">{PHONE_DISP}</a></strong></li>
            <li><span>Address</span><strong>56841 Venture Ln<br>Sunriver, OR 97707</strong></li>
            <li><span>Mail</span><strong>P.O. Box 3618</strong></li>
            <li><span>Email</span><strong>Not published — use this form or call</strong></li>
            <li><span>Hours</span><strong>Mon–Thu 8:00 AM–5:00 PM<br>Fri 8:00 AM–12:00 PM<br>Sat–Sun closed</strong></li>
          </ul>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
            <a class="btn btn-outline" href="{DIR_URL}" target="_blank" rel="noopener">Directions</a>
          </div>
          <div class="map-wrap" style="margin-top:1rem">
            <iframe title="Map to 56841 Venture Ln" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
          </div>
        </div>
        <div>
          <p class="eyebrow">Request</p>
          <h2>Tell us what you need.</h2>
          <p class="form-note">This demo stores the request in your browser only. It does not email the shop. Call <a href="{TEL}">{PHONE_DISP}</a> to actually schedule.</p>
          <div class="form-success" hidden>
            <h3>Got it, <span data-thanks-name>there</span>.</h3>
            <p>This is a demo — nothing was sent. Call <a href="{TEL}">{PHONE_DISP}</a> to reach the real shop.</p>
            <pre data-recap></pre>
          </div>
          <form class="lead-form" novalidate>
            <div class="field">
              <label for="name">Name</label>
              <input id="name" name="name" required autocomplete="name">
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="phone">Phone</label>
              <input id="phone" name="phone" type="tel" required autocomplete="tel" inputmode="tel">
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="email">Email</label>
              <input id="email" name="email" type="email" required autocomplete="email">
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="service">Service</label>
              <select id="service" name="service" required>
                <option value="">Choose one</option>
                <option>Tires</option>
                <option>Brakes</option>
                <option>Oil / maintenance</option>
                <option>Alignment</option>
                <option>A/C</option>
                <option>4x4 / AWD</option>
                <option>Check engine / electrical</option>
                <option>Other / not sure</option>
              </select>
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="vehicle">Vehicle (year, make, model)</label>
              <input id="vehicle" name="vehicle" required>
              <span class="field-error"></span>
            </div>
            <div class="field">
              <label for="message">What’s going on?</label>
              <textarea id="message" name="message" required></textarea>
              <span class="field-error"></span>
            </div>
            <button class="btn btn-primary" type="submit">Send request (demo)</button>
          </form>
        </div>
      </div>
    </section>
"""

AREAS = f"""    <section class="page-hero">
      <img src="assets/hero.jpg" alt="Ponderosa pines and Cascade peaks">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Where we work</p>
        <h1>Sunriver shop. Bend, La Pine, Bachelor.</h1>
        <p>Confirmed on the live service-area pages. Call <a href="{TEL}">{PHONE_DISP}</a>.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <ul class="area-grid">
          <li><a href="index.html"><strong>Sunriver</strong><span>56841 Venture Ln</span></a></li>
          <li><a href="bend.html"><strong>Bend</strong><span>Since 1983</span></a></li>
          <li><a href="la-pine.html"><strong>La Pine</strong><span>Down US-97</span></a></li>
          <li><a href="bachelor.html"><strong>Bachelor</strong><span>Mountain traffic</span></a></li>
        </ul>
        <p style="margin-top:1rem">The shop is in the Sunriver business park on Venture Lane. Live reviews mention walking to lunch at Josie K’s and finding the shop near the Shell after coming off the mountain.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
          <a class="btn btn-outline" href="{DIR_URL}" target="_blank" rel="noopener">Directions</a>
        </div>
      </div>
    </section>
"""

BEND = f"""    <section class="page-hero">
      <img src="assets/fourby.jpg" alt="4x4 in the shop">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Service area</p>
        <h1>Auto repair near Bend.</h1>
        <p>Shop is in Sunriver. Call <a href="{TEL}">{PHONE_DISP}</a>.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p>When drivers in Bend need cost-conscious auto repairs they call Mike’s Tire &amp; Auto Center. The live Bend page says the shop has delivered professional, competitively priced repairs to the Bend area since 1983 — foreign or domestic cars and trucks.</p>
          <p>Sunriver is a short drive south of Bend on US-97. Friday closes at noon; Mon–Thu 8–5.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
            <a class="btn btn-outline" href="{DIR_URL}" target="_blank" rel="noopener">Directions to Sunriver</a>
          </div>
        </div>
        <img src="assets/shop.jpg" alt="Shop bay">
      </div>
    </section>
"""

LAPINE = f"""    <section class="page-hero">
      <img src="assets/tires.jpg" alt="Winter tires">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Service area</p>
        <h1>Auto repair near La Pine.</h1>
        <p>Shop is in Sunriver. Call <a href="{TEL}">{PHONE_DISP}</a>.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p>The live La Pine page: quick, honest, affordable auto repair near La Pine. Family cars to muscle cars. Fair estimate before work. Regular maintenance to avoid high-cost repairs.</p>
          <p>La Pine sits south of Sunriver on US-97. Same Venture Lane shop, same hours.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
            <a class="btn btn-outline" href="{DIR_URL}" target="_blank" rel="noopener">Directions to Sunriver</a>
          </div>
        </div>
        <img src="assets/alignment.jpg" alt="Alignment rack">
      </div>
    </section>
"""

BACHELOR = f"""    <section class="page-hero">
      <img src="assets/hero.jpg" alt="Mountains behind a shop">
      <div class="scrim"></div>
      <div class="wrap">
        <p class="kicker">Service area</p>
        <h1>Auto repair near Bachelor.</h1>
        <p>56841 Venture Ln, Sunriver. Call <a href="{TEL}">{PHONE_DISP}</a>.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p>The live Bachelor page: trustworthy auto mechanic near Bachelor, convenient for residents and travelers. Address listed as 56841 Venture Ln. Services include 4x4, A/C, alignment, Asian and domestic repair, brakes, car and truck care, electric/hybrid, electrical, and electronics.</p>
          <p>Coming off the mountain with a tire light or hot brakes — that’s a common story on the live review page. Call before you drive into Bend.</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
            <a class="btn btn-outline" href="{DIR_URL}" target="_blank" rel="noopener">Directions</a>
          </div>
        </div>
        <img src="assets/brakes.jpg" alt="Brake work">
      </div>
    </section>
"""

PRIVACY = f"""    <section class="section">
      <div class="wrap" style="max-width:40rem">
        <p class="eyebrow">Demo</p>
        <h1>Privacy</h1>
        <p>This is a static demo brochure. The contact form does not transmit data to Mike’s Tire &amp; Auto Center or to any server. Submitted fields stay in this browser’s localStorage under a demo key so you can confirm the form works.</p>
        <p>The real shop’s public phone is <a href="{TEL}">{PHONE_DISP}</a>. No public email address was printed on the live site we read. Do not send real customer data through this demo.</p>
        <p><a href="index.html">Back home</a></p>
      </div>
    </section>
"""

NOTFOUND = f"""    <section class="error-page">
      <div class="wrap">
        <p class="eyebrow">404</p>
        <h1>That page isn’t in this demo.</h1>
        <p>Try home, services, or call the shop.</p>
        <div class="cta-row" style="justify-content:center">
          <a class="btn btn-primary" href="{TEL}">Call {PHONE_DISP}</a>
          <a class="btn btn-outline" href="index.html">Home</a>
          <a class="btn btn-outline" href="contact.html">Contact</a>
        </div>
      </div>
    </section>
"""

PAGES = [
    ("index.html", "Mike’s Tire & Auto Center | Sunriver, OR",
     "Tires and auto repair at 56841 Venture Ln, Sunriver. Call (541) 593-2554. Serves Bend, La Pine, Bachelor.",
     "index.html", HOME, SCHEMA),
    ("services.html", "Services | Mike’s Tire & Auto Center Sunriver",
     "Tires, brakes, alignment, 4x4, A/C, oil, electrical, hybrid/EV. Sunriver, OR. Call (541) 593-2554.",
     "services.html", SERVICES, ""),
    ("about.html", "About | Mike’s Tire & Auto Center since 1983",
     "Independent NAPA Auto Care shop in Sunriver since 1983. 56841 Venture Ln. Call (541) 593-2554.",
     "about.html", ABOUT, ""),
    ("reviews.html", "Reviews | Mike’s Tire & Auto Center",
     "Customer comments quoted from the live Sunriver shop site. Call (541) 593-2554.",
     "reviews.html", REVIEWS, ""),
    ("contact.html", "Contact | Mike’s Tire & Auto Center Sunriver",
     "Call (541) 593-2554, get directions to 56841 Venture Ln, Sunriver, OR, or send a demo request.",
     "contact.html", CONTACT, ""),
    ("areas.html", "Service areas | Sunriver, Bend, La Pine, Bachelor",
     "Mike’s Tire & Auto Center serves Sunriver, Bend, La Pine, and Bachelor from 56841 Venture Ln.",
     "areas.html", AREAS, ""),
    ("bend.html", "Auto repair near Bend | Mike’s Tire & Auto Center",
     "Sunriver shop serving Bend since 1983. Call (541) 593-2554. 56841 Venture Ln.",
     "areas.html", BEND, ""),
    ("la-pine.html", "Auto repair near La Pine | Mike’s Tire & Auto Center",
     "Honest auto repair near La Pine from the Sunriver shop. Call (541) 593-2554.",
     "areas.html", LAPINE, ""),
    ("bachelor.html", "Auto repair near Bachelor | Mike’s Tire & Auto Center",
     "Mechanic near Mt. Bachelor. 56841 Venture Ln, Sunriver. Call (541) 593-2554.",
     "areas.html", BACHELOR, ""),
    ("privacy.html", "Privacy | Mike’s Tire demo",
     "Demo site privacy: the form does not email the shop.",
     "", PRIVACY, ""),
    ("404.html", "Page not found | Mike’s Tire & Auto Center",
     "That page is not in this demo. Call (541) 593-2554.",
     "", NOTFOUND, ""),
]


def main():
    for name, title, desc, active, body, extra in PAGES:
        html = chrome(title, desc, active, body, extra)
        (ROOT / name).write_text(html, encoding="utf-8")
        print("wrote", name)

    sitemap_urls = [
        "index.html",
        "services.html",
        "about.html",
        "reviews.html",
        "contact.html",
        "areas.html",
        "bend.html",
        "la-pine.html",
        "bachelor.html",
        "privacy.html",
    ]
    # GitHub project Pages path from the prompt
    base = "https://kestrelintegrations.github.io/mikes-tire-sunriver"
    urls = []
    for u in sitemap_urls:
        loc = f"{base}/" if u == "index.html" else f"{base}/{u}"
        urls.append(
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>2026-08-24</lastmod>\n  </url>"
        )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print("wrote sitemap.xml")


if __name__ == "__main__":
    main()
