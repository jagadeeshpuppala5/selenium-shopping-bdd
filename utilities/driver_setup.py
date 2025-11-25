from selenium import webdriver


def get_driver():
    """
    Creates and returns a Chrome WebDriver instance.
    """
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    return driver
