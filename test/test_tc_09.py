import pytest

from playwright.sync_api import Page, expect

base_url="https://the-internet.herokuapp.com/"

def test_cookies(page:Page):
    page.goto(base_url)
    page.get_by_role("link",name="Cookie Consent").click()
    expect(page.get_by_text("Analytics cookies: not decided yet")).to_be_visible()

    page.get_by_role("button",name="Only necessary").click()
    expect(page.get_by_text("Analytics cookies: blocked")).to_be_visible()

    page.context.add_cookies([
        {"name":"cookie_consent","value":"all","url":"https://the-internet.herokuapp.com/cookie_consent"}
    ])
    page.reload()

    expect(page.get_by_text("Analytics cookies: allowed")).to_be_visible()

    page.context.clear_cookies(name="cookie_consent")
    page.reload()
    expect(page.get_by_text("Analytics cookies: not decided yet")).to_be_visible()
