import behave
from playwright.sync_api import sync_playwright, expect

@given("The user is on Input Text Page")
def get_into_page(context):
    context.page.goto("http://uitestingplayground.com/textinput")

@when("user inputs {username}")
def input_name(context,username):
    context.username=username
    context.page.get_by_role("textbox").fill(username)

@when("User clicks on Blue Button")
def click_button(context):
    context.page.get_by_role("button",name="Button That Should Change it's Name Based on Input Value").click()

@then("Button below has the text Juan")
def check_button_name(context):
    expect(context.page.get_by_role("button",name=context.username)).to_be_visible()

@smoke("skip")
[
    (a,b,result):
    (1,4,5),
    ("string",,5)
]

def test_add(a,b,result):

