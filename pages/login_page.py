from selenium.webdriver.common.by import By

class LoginPage:
    # 1. Define Locators
    def __init__(self, driver):
        self.driver = driver
        self.username_field = (By.ID, "user-name")
        self.password_field = (By.ID, "password")
        self.login_btn = (By.ID, "login-button")
        self.error_msg = (By.XPATH, "//h3[@data-test='error']")

    # 2. Define Actions
    def open_page(self, url):
        self.driver.get(url)

    def enter_username(self, username):
        self.driver.find_element(*self.username_field).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.password_field).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_btn).click()
        
    def get_error_message(self):
        return self.driver.find_element(*self.error_msg).text