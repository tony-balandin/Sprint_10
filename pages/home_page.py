import allure
from selenium.webdriver.common.by import By
from data import BASE_URL, ROUTE_TABS, TRANSPORT_TYPES
from locators.home_page_locators import HomePageLocators
from pages.base_page import BasePage


class HomePage(BasePage):
    def open_home_page(self):
        self.open(BASE_URL)

    def build_route(self, from_address, to_address):
        with allure.step("Построить маршрут"):
            self.fill_input(HomePageLocators.FROM_INPUT, from_address)
            self.fill_input(HomePageLocators.TO_INPUT, to_address)
            self.find_visible(HomePageLocators.TYPE_PICKER)
            self.find_visible(HomePageLocators.RESULTS_CONTAINER)

    def route_options_block_is_displayed(self):
        return self.is_visible(HomePageLocators.TYPE_PICKER)

    def get_route_options_text(self):
        text = self.get_text(HomePageLocators.RESULTS_TEXT)
        duration = self.get_text(HomePageLocators.RESULTS_DURATION)
        return f"{text} {duration}"

    def get_results_text(self):
        return self.get_text(HomePageLocators.RESULTS_TEXT)

    def get_results_duration(self):
        return self.get_text(HomePageLocators.RESULTS_DURATION)

    def select_route_tab(self, tab_key):
        tab_name = ROUTE_TABS[tab_key]
        self.click(HomePageLocators.route_mode_by_text(tab_name))
        self.find_visible(HomePageLocators.active_route_mode_by_text(tab_name))

    def select_transport_type(self, transport_key):
        if transport_key == "drive":
            self.click(HomePageLocators.DRIVE_TYPE)
            self.find_visible(HomePageLocators.ACTIVE_DRIVE_TYPE)
            return
        locator = HomePageLocators.transport_type_by_index(TRANSPORT_TYPES[transport_key])
        self.click(locator)

    def get_price_text(self):
        return self.get_text(HomePageLocators.RESULTS_TEXT)

    def get_time_text(self):
        return self.get_text(HomePageLocators.RESULTS_DURATION)

    def action_button_is_clickable(self, button_key):
        if button_key == "taxi":
            return self.is_clickable(HomePageLocators.CALL_TAXI_BUTTON)
        return self.is_clickable(HomePageLocators.BOOK_BUTTON)

    def open_taxi_order_form(self):
        self.click(HomePageLocators.CALL_TAXI_BUTTON)

    def open_drive_order_form(self):
        self.click(HomePageLocators.BOOK_BUTTON)

    def map_has_two_route_points(self):
        points = self.driver.find_elements(
            By.CSS_SELECTOR,
            "[class*='marker'], [class*='pin'], [class*='point']",
        )
        return len(points) >= 2

    def tab_is_active(self, tab_key):
        return self.is_visible(HomePageLocators.active_route_mode_by_text(ROUTE_TABS[tab_key]))

    def transport_type_is_active(self, transport_key):
        if transport_key == "drive":
            return self.is_visible(HomePageLocators.ACTIVE_DRIVE_TYPE)
        element = self.find_visible(HomePageLocators.transport_type_by_index(TRANSPORT_TYPES[transport_key]))
        class_attr = (element.get_attribute("class") or "").lower()
        return "active" in class_attr

    def transport_type_is_enabled(self, transport_key):
        if transport_key == "drive":
            element = self.find_visible(HomePageLocators.DRIVE_TYPE)
        else:
            element = self.find_visible(HomePageLocators.transport_type_by_index(TRANSPORT_TYPES[transport_key]))
        class_attr = (element.get_attribute("class") or "").lower()
        return "disabled" not in class_attr
