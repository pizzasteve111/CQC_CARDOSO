import pytest
from playwright.sync_api import Page, expect

base_url="https://the-internet.herokuapp.com/"
@pytest.mark.browser_context_args(
        http_credentials={"username":"admin","password":"admin"}
)
def test_auth(page:Page):
    page.goto(base_url)
    page.once("dialog", lambda dialog: dialog.accept())
    page.get_by_role("link",name="Basic Auth").click()
    expect(page.get_by_text("Congratulations! You must have the proper credentials")).to_be_visible()
