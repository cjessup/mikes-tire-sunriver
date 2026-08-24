"""Local visual + interaction check. Not shipped."""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent
SHOT = ROOT / "_shots"
SHOT.mkdir(exist_ok=True)
BASE = "http://127.0.0.1:8765"
PAGES = [
    "/",
    "/services.html",
    "/about.html",
    "/reviews.html",
    "/contact.html",
    "/areas.html",
    "/bend.html",
    "/la-pine.html",
    "/bachelor.html",
    "/privacy.html",
    "/404.html",
]
TEL = "tel:+15415932554"
BANNED = (
    "toto macau",
    "idnslot",
    "nirwanapoker",
    "woocommerce",
    "repairshopwebsites",
    "user-scalable=no",
    "maximum-scale=1",
)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        for path in PAGES:
            page.goto(BASE + path, wait_until="networkidle")
            name = "home" if path == "/" else path.strip("/").replace(".html", "")
            page.screenshot(path=str(SHOT / f"desk-{name}.png"), full_page=True)
            viewports = page.locator('meta[name="viewport"]').count()
            vp = page.locator('meta[name="viewport"]').get_attribute("content") or ""
            tels = page.locator(f'a[href="{TEL}"]').count()
            html = page.content().lower()
            spam = [s for s in BANNED if s in html]
            print(f"desktop {path}: viewport={viewports} content={vp!r} tel={tels} title={page.title()} spam={spam}")
            assert viewports >= 1, path
            assert "width=device-width" in vp
            assert "user-scalable=no" not in vp
            assert "maximum-scale=1" not in vp
            assert tels >= 1, path
            assert not spam, (path, spam)
            bubbles = page.locator(".card, .info-card, .bubble").count()
            assert bubbles == 0, path

        page.goto(BASE + "/contact.html", wait_until="networkidle")
        page.locator("#name").fill("Test User")
        page.locator("#phone").fill("5415932554")
        page.locator("#email").fill("test@example.com")
        page.locator("#service").select_option(label="Tires")
        page.locator("#vehicle").fill("2016 Subaru Outback")
        page.locator("#message").fill("Need winter tires mounted.")
        page.locator('button[type="submit"]').click()
        page.wait_for_selector(".form-success:not([hidden])")
        print("form success visible")
        page.screenshot(path=str(SHOT / "desk-contact-success.png"), full_page=True)

        page.goto(BASE + "/contact.html", wait_until="networkidle")
        page.locator("#name").fill("")
        page.locator('button[type="submit"]').click()
        invalid = page.locator("[aria-invalid='true']").count()
        print(f"form validation invalid fields={invalid}")
        assert invalid >= 1

        page.close()
        page = browser.new_page(
            viewport={"width": 390, "height": 844},
            is_mobile=True,
            has_touch=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)",
        )
        for path in ["/", "/services.html", "/about.html", "/reviews.html", "/contact.html", "/areas.html"]:
            page.goto(BASE + path, wait_until="networkidle")
            name = "home" if path == "/" else path.strip("/").replace(".html", "")
            sticky = page.locator(".mobile-cta").count()
            print(f"mobile {path}: sticky={sticky}")
            assert sticky == 1
            page.screenshot(path=str(SHOT / f"mob-{name}.png"), full_page=True)

        page.goto(BASE + "/", wait_until="networkidle")
        page.locator(".nav-toggle").click()
        assert page.locator("#site-nav.is-open").count() == 1
        page.screenshot(path=str(SHOT / "mob-nav.png"))
        page.locator('#site-nav a[href="services.html"]').click()
        page.wait_for_url("**/services.html")
        print("mobile nav works")

        dirs = page.locator('a[href*="google.com/maps/dir"]').count()
        print(f"directions links on services after nav: {dirs}")
        browser.close()
    print("OK")


if __name__ == "__main__":
    main()
