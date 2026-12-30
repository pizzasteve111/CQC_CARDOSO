import pytest

from playwright.sync_api import Page, expect

base_url="https://the-internet.herokuapp.com/"

def test_sum_list(page:Page):
    page.goto(base_url)
    page.get_by_role("link",name="Sortable Data Tables").click()
    #tr es fila, td es columna
    #td:nth_child me quedo con la cuarta columna
    celdas=page.locator("#table1 tbody tr td:nth-child(4)")
    expect(celdas).to_have_count(4)

    total=0
    for valor in celdas.all_inner_texts():
        total+=float(valor.replace("$", ""))

    assert total==251

