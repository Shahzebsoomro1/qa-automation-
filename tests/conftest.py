import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from py.xml import html  


@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


def pytest_html_report_title(report):
    report.title = "🛒 E-Commerce Automation Test Report"


def pytest_html_results_table_header(cells):
  
    cells.insert(1, html.th("Test Scenario"))
    
    cells.pop(2)
    
    cells.pop()


def pytest_html_results_table_row(report, cells):
   
    cells.insert(1, html.td(report.description))
   
    cells.pop(2)
    cells.pop()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
   
    test_fn = getattr(item, "function", None)
    if test_fn and test_fn.__doc__:
        
        report.description = test_fn.__doc__.strip().split("\n")[0]
    else:
        
        report.description = item.name