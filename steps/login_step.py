from behave import given, when, then
from playwright.sync_api import expect

@given("The user is on the Add/remove elements page")
def goto_page(context):
    context.page.goto("https://the-internet.herokuapp.com/")
    context.page.get_by_role("link",name="Add/Remove Elements").click()

@when("User adds {n} elements")
def add(context,n):
    int_n=int(n)
    context.n=int_n
    for i in range(int_n):
        context.page.get_by_role("button",name="Add Element").click()
    expect(context.page.get_by_role("button",name="Delete")).to_have_count(int_n)

@when("User removes {m} elements")
def delete(context,m):
    int_m=int(m)
    for i in range(int_m):
            context.page.get_by_role("button",name="Delete").first.click()
    expect(context.page.get_by_role("button",name="Delete")).to_have_count(context.n-int_m)

@then("User refreshes page")
def refresh(context):
    context.page.reload()