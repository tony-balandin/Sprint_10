import allure
import pytest

from data import LAPTOP_CHECKBOX, MORE_ABOUT_TRIP_TITLE, TAXI_TARIFFS, WORK_TARIFF


@allure.epic("Яндекс.Маршруты")
@allure.feature("Заказ тарифа Такси")
@pytest.mark.ui
@pytest.mark.taxi
class TestTaxiOrderFlow:
    @allure.title("Форма заказа такси открывается со всеми тарифами и одним активным")
    def test_taxi_order_form_contains_all_tariffs(self, opened_taxi_form):
        assert opened_taxi_form.form_is_opened()
        assert opened_taxi_form.get_tariff_count(TAXI_TARIFFS.keys()) == 6
        assert opened_taxi_form.any_tariff_is_active(TAXI_TARIFFS.keys())

    @allure.title("У каждого тарифа по hover показывается корректное описание")
    @pytest.mark.xfail(reason="В учебном сервисе подсказки тарифов могут работать нестабильно")
    def test_each_taxi_tariff_has_description_tooltip(self, opened_taxi_form):
        for tariff_name, description in TAXI_TARIFFS.items():
            opened_taxi_form.open_tariff_hint(tariff_name)
            assert opened_taxi_form.tariff_hint_is_visible(description)

    @allure.title("Под тарифами отображается блок с обязательными полями")
    def test_order_form_contains_required_fields(self, opened_taxi_form):
        assert opened_taxi_form.all_required_fields_are_displayed()

    @allure.title("Полный флоу заказа такси")
    @pytest.mark.xfail(reason="В учебном сервисе финальный заказ или детали могут работать нестабильно")
    def test_full_taxi_order_flow(self, opened_taxi_form):
        opened_taxi_form.select_tariff(WORK_TARIFF)
        selected_tariff_price = opened_taxi_form.get_selected_tariff_price()
        opened_taxi_form.enable_requirement(LAPTOP_CHECKBOX)
        opened_taxi_form.click_order_button()

        assert opened_taxi_form.waiting_modal_is_opened()
        assert opened_taxi_form.waiting_modal_has_required_elements()

        opened_taxi_form.wait_until_search_finishes()

        assert opened_taxi_form.finished_order_is_opened()
        assert opened_taxi_form.finished_order_has_required_elements()

        opened_taxi_form.open_details()
        assert opened_taxi_form.details_are_opened()
        details_text = opened_taxi_form.get_details_text()
        trip_cost_text = opened_taxi_form.get_trip_cost_text()
        assert MORE_ABOUT_TRIP_TITLE in details_text
        assert selected_tariff_price.replace(' ₽', '₽') in trip_cost_text

        opened_taxi_form.cancel_order()
        assert opened_taxi_form.order_window_is_closed()
