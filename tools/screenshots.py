#!/usr/bin/env python3
"""Screenshot pages of the test site for a chapter.

    tools/screenshots.py 02              # every shot of chapter 02
    tools/screenshots.py 02 store        # the shots tagged "store"

Two kinds of shots:

- SHOTS: single pages, (tag, file name, path, width, height, logged in[,
  a CSS selector to scroll to (or None)[, clicks]]). Put the right step on the
  site first (tools/use-step.sh), then run the tag. Heights are the part of the
  page we keep, so the figures stay readable in print.

- WALKS: a function that goes through the reader's clicks in one browser
  session, taking shots on the way (Chapter 2's installer and store). A walk
  says what it needs from the site in its docstring.

Clicks can fill in a form: "#edit-name=Sinéad" fills the field (or picks the
option in a list), "check:#edit-x" ticks a box, and a click on a submit button
waits for the next page.

Logged-in shots log in through the login form as admin / 12345 (Drush 15 has
no user:login).

Needs Python Playwright: python3 -m pip install -r requirements.txt && python3 -m playwright install chromium
(the author uses Book 1's .venv: ../developing-open-sourced-web-software-with-drupal/.venv/bin/python).
"""
import json
import os
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE = Path(os.environ.get("BASE", ROOT.parent))
SITE_DIR = Path(os.environ.get("SITE_DIR", BASE / "dunmore-and-daughters"))
OUT = ROOT / "manuscript" / "images"


def site_url():
    out = subprocess.run(["ddev", "describe", "-j"], cwd=SITE_DIR,
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)["raw"]["primary_url"]


def ddev(*args):
    subprocess.run(["ddev", *args], cwd=SITE_DIR, check=True)


SHOTS = {
    # 02: on step 02 (tools/use-step.sh 02 02). The rest of the chapter is the
    # walk below.
    "02": [
        ("store-page", "02-store-page", "/store/1", 1280, 900, True),
    ],
}


def shot(page, name, height=None):
    """A screenshot of the window; height makes the window taller first.

    Not full_page: Drupal's admin sidebar and sticky header are drawn for the
    window, and a full-page screenshot cuts them up.
    """
    if height:
        page.set_viewport_size({"width": page.viewport_size["width"], "height": height})
        page.wait_for_timeout(400)
    # Park the mouse in an empty corner: left over a menu, it opens a flyout
    # (the admin sidebar's Configuration menu covered two of Chapter 3's shots).
    size = page.viewport_size
    page.mouse.move(size["width"] - 2, size["height"] - 2)
    page.wait_for_timeout(300)
    page.wait_for_load_state("networkidle")
    page.evaluate("document.fonts.ready")
    page.screenshot(path=str(OUT / f"{name}.png"))
    print(f"manuscript/images/{name}.png")


def submit(page, selector):
    with page.expect_navigation(wait_until="networkidle", timeout=600_000):
        page.locator(selector).first.click()


def log_in(page, url):
    page.goto(url + "/user/login")
    page.fill("#edit-name", "admin")
    page.fill("#edit-pass", "12345")
    submit(page, "#edit-submit")


def walk_02(browser, url, tag):
    """Chapter 2 as the reader does it, from the installer to the store.

    Needs the site's codebase with Commerce (tools/use-step.sh 02 02). The
    database is emptied for the browser installer, and the site's snapshot
    from before is put back at the end, so the test site is as it was.
    """
    ddev("snapshot", "--name=screenshots-02")
    # The installer may write to settings.php; it's put back too.
    settings = SITE_DIR / "web/sites/default/settings.php"
    settings_before = settings.read_text()
    # The test site's configuration folder would make the installer offer
    # "Use existing configuration", which a reader's new site doesn't.
    sync = SITE_DIR / "config/sync"
    sync_aside = SITE_DIR / "config/sync-screenshots"
    sync.rename(sync_aside)
    sync.mkdir()
    try:
        ddev("dr", "sql:drop", "--no-interaction")
        context = browser.new_context(ignore_https_errors=True, device_scale_factor=2,
                                      viewport={"width": 1280, "height": 900})
        page = context.new_page()

        # The installer. DDEV has told Drupal about the database already, so
        # the installer skips that page.
        page.goto(url + "/core/install.php")
        shot(page, "02-install-language")
        submit(page, "#edit-submit")
        shot(page, "02-install-profile")
        page.check("#edit-profile-standard")
        submit(page, "#edit-submit")
        # The batch that installs the modules, then the last form.
        page.wait_for_selector("#edit-site-name", timeout=600_000)
        page.fill("#edit-site-name", "Dunmore & Daughters")
        page.fill("#edit-site-mail", "shop@dunmore.example")
        page.fill("#edit-account-name", "admin")
        page.fill("#edit-account-pass-pass1", "12345")
        page.fill("#edit-account-pass-pass2", "12345")
        page.fill("#edit-account-mail", "admin@dunmore.example")
        page.select_option("#edit-date-default-timezone", "Europe/Dublin")
        page.evaluate("document.activeElement.blur(); window.scrollTo(0, 0)")
        shot(page, "02-install-configure", height=2300)
        page.set_viewport_size({"width": 1280, "height": 900})
        submit(page, "#edit-submit")
        shot(page, "02-welcome")

        # What a visitor sees on the front page of a new site.
        visitor = browser.new_context(ignore_https_errors=True, viewport={"width": 1280, "height": 900})
        response = visitor.new_page().goto(url + "/")
        print(f"front page for a visitor: HTTP {response.status}")
        visitor.close()

        # The country, before Commerce (Commerce imports its currency).
        page.goto(url + "/admin/config/regional/settings")
        page.select_option("#edit-site-default-country", "IE")
        page.select_option("#edit-date-first-day", "1")
        shot(page, "02-regional-settings")
        submit(page, "#edit-submit")

        # Extend: Commerce's modules, and the modules they need.
        page.goto(url + "/admin/modules")
        page.fill("input.table-filter-text", "commerce")
        page.wait_for_timeout(500)
        page.evaluate("window.scrollTo(0, 0)")
        for module in ("commerce-product", "commerce-cart", "commerce-checkout"):
            page.check(f"#edit-modules-{module}-enable")
        page.evaluate("document.activeElement.blur(); window.scrollTo(0, 0)")
        shot(page, "02-extend-commerce", height=1500)
        submit(page, "#edit-submit")
        shot(page, "02-extend-dependencies", height=1000)
        page.set_viewport_size({"width": 1280, "height": 900})
        submit(page, "#edit-submit")
        shot(page, "02-extend-installed")

        # Commerce's pages.
        page.goto(url + "/admin/commerce")
        shot(page, "02-commerce-menu", height=1000)
        page.goto(url + "/admin/commerce/config")
        shot(page, "02-commerce-configuration", height=1300)
        page.set_viewport_size({"width": 1280, "height": 900})
        page.goto(url + "/admin/commerce/config/currencies")
        shot(page, "02-currencies")
        page.goto(url + "/admin/commerce/config/store-types")
        shot(page, "02-store-types")

        # The store.
        page.goto(url + "/store/add/online")
        page.fill("#edit-name-0-value", "Dunmore & Daughters")
        page.fill("#edit-mail-0-value", "shop@dunmore.example")
        page.select_option("#edit-default-currency", "EUR")
        page.select_option("select[name='address[0][address][country_code]']", "IE")
        page.wait_for_selector("input[name='address[0][address][address_line1]']")
        page.wait_for_timeout(500)
        page.fill("input[name='address[0][address][address_line1]']", "Main Street")
        page.fill("input[name='address[0][address][locality]']", "Clooraghan")
        page.select_option("select[name='address[0][address][administrative_area]']", "CE")
        page.evaluate("document.activeElement.blur(); window.scrollTo(0, 0)")
        shot(page, "02-store-add", height=1700)
        page.set_viewport_size({"width": 1280, "height": 900})
        submit(page, "#edit-submit")
        shot(page, "02-store-saved")
        context.close()
    finally:
        sync.rmdir() if sync.exists() and not any(sync.iterdir()) else None
        if sync_aside.exists():
            if sync.exists():
                subprocess.run(["rm", "-rf", str(sync)], check=True)
            sync_aside.rename(sync)
        settings.chmod(0o644)
        settings.write_text(settings_before)
        ddev("snapshot", "restore", "screenshots-02")
        ddev("dr", "cache:rebuild")
        ddev("snapshot", "--cleanup", "--name=screenshots-02", "-y")


def use_step(chapter, step):
    subprocess.run([str(ROOT / "tools" / "use-step.sh"), chapter, step], check=True)


def walk_03(browser, url, tag):
    """Chapter 3: products, variations, media, departments and addresses.

    Needs the test site at Chapter 3's step 06 or 04 (tools/use-step.sh 03 06).
    The walk puts the site on step 04 for the product page before it's tidied,
    then on 05 and 06, and leaves it on 06. Forms are filled in as the reader
    fills them, but not saved: the steps have made what they make already.
    """
    use_step("03", "04")
    context = browser.new_context(ignore_https_errors=True, device_scale_factor=2,
                                  viewport={"width": 1280, "height": 900})
    page = context.new_page()
    log_in(page, url)
    visitor = browser.new_context(ignore_https_errors=True, device_scale_factor=2,
                                  viewport={"width": 1280, "height": 900})
    vpage = visitor.new_page()

    def go(path):
        page.set_viewport_size({"width": 1280, "height": 900})
        page.goto(url + path)
        page.wait_for_load_state("networkidle")

    def tidy():
        page.evaluate("document.activeElement.blur(); window.scrollTo(0, 0)")

    # Media.
    go("/admin/structure/media")
    shot(page, "03-media-types", height=700)
    go("/admin/content/media-grid")
    shot(page, "03-media-library-page", height=900)

    # Departments.
    go("/admin/structure/taxonomy/add")
    page.fill("#edit-name", "Departments")
    page.wait_for_timeout(800)
    page.fill("#edit-description", "The shop's departments. Every product belongs to one, and its address starts with it.")
    tidy()
    shot(page, "03-vocabulary-add", height=900)
    go("/admin/structure/taxonomy/manage/departments/overview")
    shot(page, "03-departments", height=1250)

    # Product and variation types.
    go("/admin/commerce/config/product-types")
    shot(page, "03-product-types", height=600)
    go("/admin/commerce/config/product-types/add")
    page.fill("#edit-label", "Merchandise")
    page.wait_for_timeout(800)
    page.fill("#edit-description", "Goods with the shop's name on them: the anniversary range, and what comes after it.")
    tidy()
    shot(page, "03-product-type-add", height=1050)
    go("/admin/commerce/config/product-variation-types/merchandise/edit")
    shot(page, "03-variation-type-edit", height=850)

    # Fields.
    go("/admin/commerce/config/product-types/merchandise/edit/fields")
    shot(page, "03-manage-fields", height=650)
    go("/admin/commerce/config/product-types/merchandise/edit/fields/add-field")
    page.get_by_text("Reference", exact=True).first.click()
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(800)
    page.locator(".ui-dialog input[name='label']").fill("Department")
    page.get_by_text("Taxonomy term", exact=True).first.click()
    page.wait_for_timeout(800)
    page.evaluate("document.activeElement.blur()")
    shot(page, "03-field-add-reference", height=1100)
    go("/admin/commerce/config/product-types/merchandise/edit/fields/commerce_product.merchandise.field_department")
    shot(page, "03-field-department", height=1720)
    go("/admin/commerce/config/product-variation-types/merchandise/edit/fields/commerce_product_variation.merchandise.field_images")
    shot(page, "03-field-images", height=1920)

    # Products.
    go("/product/add/merchandise")
    page.fill("#edit-title-0-value", "Enamel Mug")
    page.locator(".ck-editor__editable").first.click()
    page.keyboard.type("A white enamel mug with a green rim and the anniversary badge.")
    page.select_option("select[name='field_department']", label="Gifts")
    tidy()
    shot(page, "03-product-add", height=950)
    go("/product/4/variations")
    shot(page, "03-variations-tab", height=750)
    go("/product/4/variations/add")
    page.fill("#edit-title-0-value", "Shopfront Print, A4 (21 × 29.7 cm)")
    page.fill("#edit-sku-0-value", "ANN-PRINT-A4")
    page.fill("input[name='price[0][number]']", "20.00")
    tidy()
    shot(page, "03-variation-add", height=1000)
    page.get_by_role("button", name="Add media").click()
    page.wait_for_selector(".media-library-widget-modal", timeout=30_000)
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(1000)
    shot(page, "03-media-library-modal", height=1000)
    go("/admin/commerce/products")
    shot(page, "03-products", height=800)

    # The product page as a visitor sees it, before it's tidied.
    vpage.goto(url + "/product/4")
    vpage.wait_for_load_state("networkidle")
    shot(vpage, "03-product-page-before", height=1100)

    # Step 05: the Add to cart form and the display.
    use_step("03", "05")
    go("/admin/commerce/config/order-item-types/default/edit/form-display/add_to_cart")
    shot(page, "03-add-to-cart-form-display", height=1050)
    go("/admin/commerce/config/product-types/merchandise/edit/display/default")
    shot(page, "03-manage-display", height=1150)
    vpage.set_viewport_size({"width": 1280, "height": 900})
    vpage.goto(url + "/product/4")
    vpage.wait_for_load_state("networkidle")
    shot(vpage, "03-product-page", height=900)
    vpage.select_option("select[name='purchased_entity[0][variation]']", label="Shopfront Print, A2 (42 × 59.4 cm)")
    vpage.wait_for_timeout(2500)
    vpage.evaluate("document.activeElement.blur()")
    shot(vpage, "03-product-page-a2", height=900)

    # Step 06: addresses.
    use_step("03", "06")
    go("/admin/config/search/path/patterns/add")
    page.select_option("#edit-type", "canonical_entities:commerce_product")
    page.wait_for_load_state("networkidle")
    page.wait_for_selector("input[name='pattern']")
    page.wait_for_timeout(800)
    page.fill("input[name='pattern']", "[commerce_product:field_department:entity:name]/[commerce_product:title]")
    page.fill("#edit-label", "Products")
    page.wait_for_timeout(800)
    tidy()
    shot(page, "03-pathauto-pattern", height=1300)
    go("/admin/config/search/path/update_bulk")
    shot(page, "03-bulk-generate", height=900)
    go("/admin/config/search/path")
    shot(page, "03-url-aliases", height=880)
    visitor.close()
    context.close()


WALKS = {
    "02": walk_02,
    "03": walk_03,
}


def main(chapter, tag=None):
    url = site_url()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        if chapter in WALKS and tag in (None, "walk"):
            WALKS[chapter](browser, url, tag)
        shots = [s for s in SHOTS.get(chapter, []) if tag is None or s[0] == tag]
        for t, name, path, width, height, logged_in, *extra in shots:
            scroll = extra[0] if extra else None
            clicks = extra[1] if len(extra) > 1 else []
            if isinstance(clicks, str):
                clicks = [clicks]
            context = browser.new_context(ignore_https_errors=True, device_scale_factor=2,
                                          viewport={"width": width, "height": height})
            page = context.new_page()
            if logged_in:
                log_in(page, url)
            page.goto(url + path)
            page.wait_for_load_state("networkidle")
            if scroll:
                page.locator(scroll).first.evaluate("el => el.scrollIntoView()")
                page.wait_for_timeout(600)
            for selector in clicks:
                if selector.startswith("check:"):
                    page.check(selector[6:])
                    continue
                if "=" in selector and not selector.startswith("["):
                    field, value = selector.split("=", 1)
                    target = page.locator(field).first
                    if target.evaluate("el => el.tagName") == "SELECT":
                        target.select_option(value)
                    else:
                        target.fill(value)
                    continue
                page.locator(selector).first.click()
                page.wait_for_load_state("networkidle")
                page.wait_for_timeout(600)
            shot(page, name)
            context.close()
        browser.close()


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
