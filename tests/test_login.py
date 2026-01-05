import pytest
from pages.login_page import LoginPage

class TestLogin:

    def test_valid_login(self, driver):
        """
        Test Case 1: Verify Valid Login
        Steps:
        1. Open SauceDemo URL
        2. Enter valid username and password
        3. Click Login
        4. Verify 'inventory' is in the URL
        """
        print("\nStarting Test: Verify Valid Login")
        
        login_page = LoginPage(driver)
        
        print("Step 1: Opening Browser...")
        login_page.open_page("https://www.saucedemo.com/")
        
        print("Step 2: Entering Credentials...")
        login_page.enter_username("standard_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()
        
        print("Step 3: Verifying Success...")
        assert "inventory" in driver.current_url
        print("Test Passed: Login Successful")

    def test_invalid_login(self, driver):
        """
        Test Case 2: Verify Invalid Login Handling
        Steps:
        1. Enter wrong credentials
        2. Click Login
        3. Verify error message appears
        """
        print("\nStarting Test: Verify Invalid Login")
        
        login_page = LoginPage(driver)
        login_page.open_page("https://www.saucedemo.com/")
        
        print("Step 1: Entering Wrong Credentials...")
        login_page.enter_username("wrong_user")
        login_page.enter_password("wrong_pass")
        login_page.click_login()
        
        print("Step 2: Checking Error Message...")
        error_text = login_page.get_error_message()
        assert "Epic sadface" in error_text
        print(f"Test Passed: Error verified -> {error_text}")