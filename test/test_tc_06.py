import pytest

from playwright.sync_api import Page, expect

base_url="https://the-internet.herokuapp.com/"

def test_controls(page:Page):
    page.goto(base_url)
    page.get_by_role("link",name="Dynamic Controls").click()
    box=page.get_by_role("textbox")
    expect(box).to_be_disabled()
    page.get_by_role("button",name="Enable").click()
    expect(box).to_be_enabled()
    box.fill("hola")

    expect(box).to_have_value("hola")