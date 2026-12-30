#alert handling
from playwright.sync_api import Page, expect
base_url="https://the-internet.herokuapp.com/"
def test_alert(page:Page):
    page.goto(base_url)

    page.once("dialog", lambda dialog: dialog.accept())

    page.get_by_role("link",name="JavaScript Alerts").click()
    page.get_by_role("button",name="Click for JS Alert").click()

    expect(page.get_by_text("You successfully clicked an alert")).to_be_visible()



