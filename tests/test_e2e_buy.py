import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

class TestE2E:
    def test_complete_buying_flow(self, driver):
        """
        Test Case 3: End-to-End E-Commerce Buying Flow
        Scenario:
        1. User logs in with valid credentials
        2. User adds a 'Backpack' to the cart
        3. User proceeds to Checkout
        4. User enters shipping info
        5. User completes order and sees 'Thank You' message
        """
        print("\nStarting Test: E2E Buying Flow")

        # 1. Login
        print("Step 1: Logging in...")
        login_page = LoginPage(driver)
        login_page.open_page("https://www.saucedemo.com/")
        login_page.enter_username("standard_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login()

        # 2. Add Item
        print("Step 2: Adding Backpack to Cart...")
        inventory_page = InventoryPage(driver)
        inventory_page.add_backpack_to_cart()
        inventory_page.go_to_cart()

        # 3. Checkout
        print("Step 3: Proceeding to Checkout...")
        checkout_page = CheckoutPage(driver)
        checkout_page.click_checkout()
        
        print("Step 4: Entering Shipping Info...")
        checkout_page.enter_shipping_info("John", "Doe", "12345")
        checkout_page.finish_order()

        # 4. Validation
        print("Step 5: Verifying Order Completion...")
        success_text = checkout_page.get_success_message()
        assert "Thank you for your order" in success_text
        print("Test Passed: Order Completed Successfully")