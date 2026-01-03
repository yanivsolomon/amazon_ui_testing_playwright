import pytest
from playwright.sync_api import sync_playwright, Page
import time

BASE_URL = "https://www.amazon.com"


# ---------------- Setup and teardown using pytest fixtures ----------------
@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.set_viewport_size({"width": 1920, "height": 1080})
        yield page
        browser.close()


# ---------------- 1. Logo Testing (size, href, location) ----------------
# Test that the Amazon logo is visible, has the correct size, href, and position on the homepage
def test_logo(page: Page):
    page.goto(BASE_URL)
    logo = page.locator("//a[@id='nav-logo-sprites']").first
    assert logo.bounding_box() is not None  # make sure element is visible
    box = logo.bounding_box()
    assert round(box['height']) == 50
    assert round(box['width']) == 114
    assert logo.get_attribute("href") == '/ref=nav_logo'
    assert round(box['x']) == 12
    assert round(box['y']) == 5


# ---------------- 2. Menu Testing ----------------
# Test that the main menu icon has correct style and expands to show all expected submenu items
def test_menu(page: Page):
    page.goto(BASE_URL)
    menu = page.locator("//span[@class='hm-icon-label']")
    font_family = menu.evaluate("el => window.getComputedStyle(el).fontFamily")
    color = menu.evaluate("el => window.getComputedStyle(el).color")
    background = menu.evaluate("el => window.getComputedStyle(el).backgroundColor")
    box = menu.bounding_box()

    assert "Arial, sans-serif" in font_family
    assert color == "rgb(255, 255, 255)"
    assert background == "rgba(0, 0, 0, 0)"
    assert round(box['height']) == 12
    assert round(box['width']) == 23

    # Fetch menu titles
    menu.click()
    time.sleep(1)
    item_titles = [
        page.locator("//div[normalize-space()='Digital Content & Devices']").first.inner_text(),
        page.locator("//div[normalize-space()='Shop by Department']").first.inner_text(),
        page.locator("//div[normalize-space()='Programs & Features']").first.inner_text(),
        page.locator("//div[normalize-space()='Help & Settings']").first.inner_text(),
    ]
    # assert sub menus shown
    assert item_titles == ["Digital Content & Devices", "Shop by Department", "Programs & Features", "Help & Settings"]


# ---------------- 3. Main Colors Testing ----------------
# Verify that the header, body, and footer have the correct background colors
def test_colors(page: Page):
    page.goto(BASE_URL)
    header_color = page.locator("#navbar").evaluate("el => window.getComputedStyle(el).backgroundColor")
    body_color = page.locator("body").evaluate("el => window.getComputedStyle(el).backgroundColor")
    footer_color = page.locator("#navFooter").evaluate("el => window.getComputedStyle(el).backgroundColor")
    print("Header:", header_color)
    print("Body:", body_color)
    print("Footer:", footer_color)
    assert header_color == "rgb(19, 25, 33)"
    assert body_color == "rgb(255, 255, 255)"
    assert footer_color == "rgb(35, 47, 62)"


# ---------------- 4. Search Bar Testing ----------------
# Verify the search bar's placeholder, size, and colors are correct
def test_search_bar(page: Page):
    page.goto(BASE_URL)
    search_bar = page.locator("//input[@id='twotabsearchtextbox']")
    placeholder = search_bar.get_attribute("placeholder")
    size = search_bar.bounding_box()
    bg_color = search_bar.evaluate("el => window.getComputedStyle(el).backgroundColor")
    color = search_bar.evaluate("el => window.getComputedStyle(el).color")
    assert placeholder == "Search Amazon"
    assert round(size['height']) == 38
    assert round(size['width']) == 543
    assert bg_color == "rgba(0, 0, 0, 0)"
    assert color == "rgb(17, 17, 17)"


# ---------------- 5. Add To Cart Logo ----------------
# Verify the Add To Cart icon's size and colors are correct
def test_add_to_cart(page: Page):
    page.goto(BASE_URL)
    addtocart = page.locator("//span[@id='nav-cart-count']")
    size = addtocart.bounding_box()
    bg_color = addtocart.evaluate("el => window.getComputedStyle(el).backgroundColor")
    color = addtocart.evaluate("el => window.getComputedStyle(el).color")
    assert round(size['height']) == 16
    assert round(size['width']) == 19
    assert bg_color == "rgba(0, 0, 0, 0)"
    assert color == "rgb(240, 136, 4)"
