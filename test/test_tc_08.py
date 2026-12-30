import pytest

from playwright.sync_api import Page, expect

base_url="https://the-internet.herokuapp.com/"

def test_frames(page:Page):
    page.goto(base_url)
    page.get_by_role("link", name="Nested Frames").click()

    bottom_frame=page.frame_locator("[name='BOTTOM']")
    left_frame=bottom_frame.frame_locator("[name='LEFT']")

    expect(left_frame.locator("body")).to_have_text("LEFT")