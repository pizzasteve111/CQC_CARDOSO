from playwright.sync_api import Page, expect

base_url="https://the-internet.herokuapp.com/"

def test_js_alert(page:Page):
    page.goto(base_url)
    page.get_by_role("link",name="JavaScript Alerts").click()
    #orden antes de que pase
    page.once("dialog", lambda dialog: dialog.accept())

    page.get_by_role("button",name="Click for JS Alert").click()
    
    
    expect(page.locator("#result")).to_have_text("You successfully clicked an alert")
