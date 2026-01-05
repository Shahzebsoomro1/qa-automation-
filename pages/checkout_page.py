from selenium.webdriver.common.by import By

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        # Locators
        self.checkout_btn = (By.ID, "checkout")
        self.first_name = (By.ID, "first-name")
        self.last_name = (By.ID, "last-name")
        self.zip_code = (By.ID, "postal-code")
        self.continue_btn = (By.ID, "continue")
        self.finish_btn = (By.ID, "finish")
        self.success_msg = (By.CLASS_NAME, "complete-header")

    def click_checkout(self):
        self.driver.find_element(*self.checkout_btn).click()

    def enter_shipping_info(self, f_name, l_name, zip):
        self.driver.find_element(*self.first_name).send_keys(f_name)
        self.driver.find_element(*self.last_name).send_keys(l_name)
        self.driver.find_element(*self.zip_code).send_keys(zip)
        self.driver.find_element(*self.continue_btn).click()

    def finish_order(self):
        self.driver.find_element(*self.finish_btn).click()

    def get_success_message(self):
        return self.driver.find_element(*self.success_msg).text