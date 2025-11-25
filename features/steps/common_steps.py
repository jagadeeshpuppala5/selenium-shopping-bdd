from behave import given, when
from pages.Home_page import HomePage


@given('user is on home page')
def step_user_on_home_page(context):
    base_url = context.config_data["base_url"]
    context.driver.get(base_url)


@when('user clicks on Signup/Login link')
def step_user_clicks_signup_login(context):
    home = HomePage(context.driver)
    home.click_signup_login()
