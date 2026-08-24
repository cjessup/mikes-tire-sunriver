# Build notes - Mike's Tire & Auto Center (Sunriver) demo

- **Pages:** https://cjessup.github.io/mikes-tire-sunriver/
- **Repo:** https://github.com/cjessup/mikes-tire-sunriver
- **Folder:** D:\GrokBot-SiteBuilder\mikes-tire-sunriver
- **Grok CLI (exact):** `C:\Users\curti\.grok\bin\grok.exe --cwd "D:\GrokBot-SiteBuilder\mikes-tire-sunriver" -m grok-4.6 --reasoning-effort high --always-approve --output-format plain --no-alt-screen --no-plan --max-turns 80 --prompt-file "D:\GrokBot-SiteBuilder\_wsr-46-prompt.md"`
- **Pages check:** HTTP 200 at 12:04 PM PT on 2026-08-24 (`status: built`, source `main` `/`)

Static HTML/CSS/JS rebuild. The repairshopwebsites template / WordPress was not migrated.

Live original: https://www.mikestireandautosunriver.com/

The business was not contacted. Sheets and YouTrack were not edited.

## Facts used (confirmed on the live site)

- Name: Mike's Tire & Auto Center
- Address: 56841 Venture Ln, Sunriver, OR 97707 (P.O. Box 3618 on the location page)
- Phone: (541) 593-2554 - live homepage prints this as plain text / "Call Us Today"; this demo uses `tel:+15415932554` on every phone display
- Hours (homepage / location page): Mon-Thu 8:00AM-5:00PM, Fri 8:00AM-12:00PM, Sat-Sun Closed
- Since 1983 (Bend area page)
- Service areas: Sunriver, Bend, La Pine, Bachelor
- Services from live pages: tires (Cooper, Firestone, Goodyear, Hankook, Michelin listed), brakes, alignment, 4x4/AWD, A/C, oil / 30-60-90K, electrical, engine and transmission; while-you-wait maintenance; many A/C, brake, and transmission jobs same day; estimate before work
- NAPA Auto Care Center / certified mechanics / domestic and import / hybrids-EV as published
- 12-month / 12,000-mile Confidence Plus warranty as published on their guarantee page
- Partner marks displayed on the live site: ASE, Jasper, NAPA, Mitchell1, BG, Interstate Batteries, Sunriver Chamber, Firestone, Goodyear, Michelin, Hankook
- Reviews quoted with names and dates from the live testimonials (Nolan Brough 05/21/2025, Sylvia Moore 03/27/2025, Felicia Daniel 02/13/2025, Cory Edwards 01/28/2025, and others printed there)

## Facts omitted / not invented

- Public email (none printed -- form is localStorage / in-browser only and does not email the shop)
- Invented prices, star ratings, awards, amenities, or staff bios
- Staff names (Tye/Mitzi appear only inside quoted customer reviews)
- Scraped shop photos (original SVG logo/favicon + generated Central Oregon shop images)
- Individual make landing pages, blog/tips, careers, PHP appointment/survey tools
- Auto Value / Bumper-to-Bumper leftover template language beyond the 12k/12mo figure they publish

## Issues fixed

| Live repairshopwebsites brochure | This demo |
| --- | --- |
| Homepage "Call Us Today" / phone is plain text; no `tel:` | Every number is `tel:+15415932554` |
| Dated text-heavy template | Mobile-first independent shop look, compact chips (no fat white bubbles) |
| Weak conversion path | Working Call + Directions (56841 Venture Ln, Sunriver, OR) + Contact; sticky mobile bar |
| Viewport / desktop-era layout | `width=device-width, initial-scale=1`, pinch-zoom allowed |

## Delivered pages

index.html, services.html, about.html, reviews.html, contact.html, areas.html, bend.html, la-pine.html, bachelor.html, privacy.html, 404.html, .nojekyll, robots.txt, sitemap.xml, css/styles.css, js/main.js, original SVG + generated assets.

## Blockers

- YouTrack WSR-46 was login-walled; ranking used as given (High, repairshopwebsites, tap-to-call / directions / contact).
- No other blockers. SSH remotes fail on this machine; push used HTTPS (`https://github.com/cjessup/mikes-tire-sunriver.git`).
- Next WSR was not started.
