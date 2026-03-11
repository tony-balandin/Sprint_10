import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from data import FROM_ADDRESS, TO_ADDRESS
from pages.home_page import HomePage
from pages.taxi_order_page import TaxiOrderPage


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def home_page(driver):
    page = HomePage(driver)
    page.open_home_page()
    return page


@pytest.fixture
def built_route(home_page):
    home_page.build_route(FROM_ADDRESS, TO_ADDRESS)
    return home_page


@pytest.fixture
def opened_taxi_form(built_route):
    built_route.select_route_tab("fast")
    built_route.open_taxi_order_form()
    return TaxiOrderPage(built_route.driver)
