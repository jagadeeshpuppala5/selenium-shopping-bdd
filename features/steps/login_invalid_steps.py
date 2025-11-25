from behave import when, then
from pages.Loginpage import LoginPage


@when('enters invalid email "{email}" and password "{password}"')
def step_enter_invalid_credentials(context, email, password):
    login_page = LoginPage(context.driver)
    login_page.login(email, password)


@then('"{expected_text}" should be displayed')
def step_verify_invalid_login_error(context, expected_text):
    login_page = LoginPage(context.driver)
    actual_text = login_page.get_error_message()

    assert expected_text in actual_text, (
        f"Expected error message '{expected_text}', but got '{actual_text}'"
    )
