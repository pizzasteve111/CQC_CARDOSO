import pytest
from playwright.sync_api import Page, expect

base_url="https://the-internet.herokuapp.com/"

def test_windows(page:Page):
    page.goto(base_url)
    page.get_by_role("link",name="Multiple Windows").click()

    with page.expect_popup() as info:
        page.get_by_role("link",name="Click Here").click()

    new_window=info.value

    expect(new_window.get_by_text("New Window")).to_be_visible
