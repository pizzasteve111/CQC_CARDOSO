import pytest
from playwright.sync_api import Page, expect

base_url="https://the-internet.herokuapp.com/"

def test_download(page:Page):
    page.goto(base_url)
    page.get_by_role("link",name="File Download").click()
    file_link=page.get_by_role("link",name="browsertest.txt")

    with page.expect_download() as data:
        file_link.click()

    download=data.info()

    assert download.suggested_filename=="browsertest.txt"