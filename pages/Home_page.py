from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.signup_login_link = (By.LINK_TEXT, "Signup / Login")

    def click_signup_login(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.signup_login_link)
        ).click()
