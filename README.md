# 🛒 Selenium Python Automation Framework (POM)

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat&logo=python)
![Selenium](https://img.shields.io/badge/Selenium-4.x-green?style=flat&logo=selenium)
![Pytest](https://img.shields.io/badge/Pytest-Framework-yellow?style=flat&logo=pytest)

## 📌 Project Overview
This repository contains a scalable **Test Automation Framework** built to validate the end-to-end business flows of the [SauceDemo](https://www.saucedemo.com/) e-commerce application. 

The framework is designed using the **Page Object Model (POM)** design pattern, ensuring that test logic is strictly separated from page-specific locators and actions. This structure allows for easy maintenance and high reusability of code.

## 🚀 Key Features
* **Page Object Model (POM):** Modular architecture with separate files for `Login`, `Inventory`, and `Checkout` pages.
* **Custom Reporting:** Integrated `pytest-html` with custom hooks (`conftest.py`) to generate business-readable HTML reports with step-by-step descriptions.
* **Robust Synchronization:** Uses `Implicit` and `Explicit` waits to handle dynamic element loading.
* **Cross-Browser Ready:** Uses `webdriver-manager` to automatically handle browser driver binaries.
* **CI/CD Ready:** Structured to be easily integrated with Jenkins or GitHub Actions.

## 📂 Project Structure
```text
SauceDemo_Automation/
│
├── pages/                 # 🟢 Page Objects (Locators & Methods)
│   ├── login_page.py      # Logic for Login Screen
│   ├── inventory_page.py  # Logic for Product Catalog
│   └── checkout_page.py   # Logic for Cart & Payment
│
├── tests/                 # 🟡 Test Scripts (Pytest)
│   ├── test_login.py      # Login Verification Tests
│   └── test_e2e_buy.py    # Full End-to-End Buying Flow
│
├── conftest.py            # 🔵 Test Configuration & Reporting Hooks
├── pytest.ini             # ⚙️ Pytest System Settings
├── requirements.txt       # 📦 Project Dependencies
└── README.md              # 📄 Project Documentation
