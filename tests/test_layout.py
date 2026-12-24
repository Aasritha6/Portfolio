"""Opens the page in a real browser at phone and desktop sizes."""
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

URL = (Path(__file__).parent.parent / "index.html").as_uri()


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()


def open_page(browser, width):
    page = browser.new_page(viewport={"width": width, "height": 800})
    page.goto(URL, wait_until="domcontentloaded")
    return page


@pytest.mark.parametrize("width", [320, 375, 768])
def test_menu_is_visible_and_fits(browser, width):
    page = open_page(browser, width)
    links = page.locator(".nav-links a")
    assert links.count() == 4
    for link in links.all():
        assert link.is_visible()
        box = link.bounding_box()
        assert box["x"] >= 0 and box["x"] + box["width"] <= width


@pytest.mark.parametrize("width", [320, 375])
def test_project_cards_fit_on_phones(browser, width):
    page = open_page(browser, width)
    grid = page.locator("#projects-grid").bounding_box()
    cards = page.locator(".project-card")
    assert cards.count() > 0
    for card in cards.all():
        box = card.bounding_box()
        assert box["x"] + box["width"] <= grid["x"] + grid["width"]


def test_mouse_pointer_is_shown(browser):
    page = open_page(browser, 1280)
    hidden = page.evaluate(
        "[...document.querySelectorAll('*')].filter(e => getComputedStyle(e).cursor === 'none').length"
    )
    assert hidden == 0


def test_card_links_stay_inside_the_card_text_on_small_phones(browser):
    page = open_page(browser, 320)
    for card in page.locator(".project-card").all():
        text = card.locator(".project-desc").bounding_box()
        links = card.locator(".project-links").bounding_box()
        assert links["x"] + links["width"] <= text["x"] + text["width"] + 1


def test_menu_does_not_cover_the_section_it_opens(browser):
    page = open_page(browser, 375)
    page.add_style_tag(content="html { scroll-behavior: auto !important; } .reveal { transition: none !important; }")
    for name in ["about", "projects", "skills"]:
        page.locator(f".nav-links a[href='#{name}']").click()
        page.wait_for_timeout(300)
        menu = page.locator("nav").bounding_box()
        label = page.locator(f"#{name} .section-label").bounding_box()
        assert label["y"] >= menu["y"] + menu["height"]
