import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.taxi_order_page_locators import TaxiOrderPageLocators
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):
    def form_is_opened(self):
        return self.is_visible(TaxiOrderPageLocators.TARIFF_PICKER)

    def get_tariff_count(self, tariff_names):
        count = 0
        for name in tariff_names:
            if self.is_visible(TaxiOrderPageLocators.tariff_card_by_title(name)):
                count += 1
        return count

    def any_tariff_is_active(self, tariff_names):
        return self.is_visible(TaxiOrderPageLocators.ACTIVE_TARIFF)

    def open_tariff_hint(self, tariff_name):
        card = self.find_visible(TaxiOrderPageLocators.tariff_card_by_title(tariff_name))
        info_button = card.find_element(*TaxiOrderPageLocators.TARIFF_INFO_BUTTONS)
        self.hover_on_element(info_button)

    def tariff_hint_is_visible(self, description_text):
        tooltip = self.find_visible(TaxiOrderPageLocators.tariff_tooltip_by_title(description_text.split()[0]))
        return description_text in tooltip.text

    def field_is_displayed(self, field_name):
        field_map = {
            "Телефон": TaxiOrderPageLocators.PHONE_BUTTON,
            "Способ оплаты": TaxiOrderPageLocators.PAYMENT_BUTTON,
            "Комментарий водителю": TaxiOrderPageLocators.COMMENT_INPUT,
            "Требования к заказу": TaxiOrderPageLocators.REQUIREMENTS_BLOCK,
        }
        return self.is_visible(field_map[field_name])

    def all_required_fields_are_displayed(self):
        return (
            self.is_visible(TaxiOrderPageLocators.PHONE_BUTTON)
            and self.is_visible(TaxiOrderPageLocators.PAYMENT_BUTTON)
            and self.is_visible(TaxiOrderPageLocators.COMMENT_INPUT)
            and self.is_visible(TaxiOrderPageLocators.REQUIREMENTS_BLOCK)
        )

    def select_tariff(self, tariff_name):
        self.click(TaxiOrderPageLocators.tariff_card_by_title(tariff_name))

    def enable_requirement(self, requirement_name):
        if requirement_name == "Столик для ноутбука":
            self.click(TaxiOrderPageLocators.NOTEBOOK_SWITCH)

    def click_order_button(self):
        self.click(TaxiOrderPageLocators.ORDER_BUTTON)

    def waiting_modal_is_opened(self):
        return self.is_visible(TaxiOrderPageLocators.SEARCH_CAR_TITLE)

    def waiting_modal_has_required_elements(self):
        return (
            self.is_visible(TaxiOrderPageLocators.SEARCH_CAR_TITLE)
            and self.is_visible(TaxiOrderPageLocators.ORDER_TIMER)
            and self.is_visible(TaxiOrderPageLocators.CANCEL_BUTTON)
            and self.is_visible(TaxiOrderPageLocators.DETAILS_BUTTON)
        )

    def wait_until_search_finishes(self, timeout=35):
        with allure.step("Дождаться завершения поиска машины"):
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(TaxiOrderPageLocators.SUCCESS_ORDER_TITLE)
            )

    def finished_order_is_opened(self):
        return self.is_visible(TaxiOrderPageLocators.SUCCESS_ORDER_TITLE)

    def finished_order_has_required_elements(self):
        return (
            self.is_visible(TaxiOrderPageLocators.SUCCESS_ORDER_TITLE)
            and self.is_visible(TaxiOrderPageLocators.CAR_NUMBER)
            and self.is_visible(TaxiOrderPageLocators.DRIVER_NAME)
            and self.is_visible(TaxiOrderPageLocators.DRIVER_RATING)
            and self.is_visible(TaxiOrderPageLocators.CANCEL_BUTTON)
            and self.is_visible(TaxiOrderPageLocators.DETAILS_BUTTON)
        )

    def open_details(self):
        self.click(TaxiOrderPageLocators.DETAILS_BUTTON)

    def details_are_opened(self):
        return (
            self.is_visible(TaxiOrderPageLocators.ADDRESS_FROM)
            and self.is_visible(TaxiOrderPageLocators.ADDRESS_TO)
            and self.is_visible(TaxiOrderPageLocators.PAYMENT_VALUE)
            and self.is_visible(TaxiOrderPageLocators.MORE_ABOUT_TRIP_HEADER)
        )

    def get_details_text(self):
        return self.get_text(TaxiOrderPageLocators.ORDER_DETAILS)

    def get_selected_tariff_price(self):
        return self.get_text(TaxiOrderPageLocators.ACTIVE_TARIFF_PRICE)

    def get_trip_cost_text(self):
        return self.get_text(TaxiOrderPageLocators.TRIP_INFO_VALUE)

    def cancel_order(self):
        self.click(TaxiOrderPageLocators.CANCEL_BUTTON)

    def order_window_is_closed(self):
        return not self.is_visible(TaxiOrderPageLocators.ORDER_BODY, timeout=2)
