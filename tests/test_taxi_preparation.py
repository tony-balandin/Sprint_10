import allure
import pytest

from data import CUSTOM_TRANSPORT_KEYS


@allure.epic("Яндекс.Маршруты")
@allure.feature("Подготовка к заказу такси")
@pytest.mark.ui
@pytest.mark.taxi
class TestTaxiPreparation:
    @allure.title("При переключении табов меняется активный таб и пересчитываются время и стоимость")
    def test_switch_between_optimal_and_fast_changes_active_tab_time_and_price(self, built_route):
        built_route.select_route_tab("optimal")
        assert built_route.tab_is_active("optimal")

        optimal_price = built_route.get_price_text()
        optimal_time = built_route.get_time_text()

        built_route.select_route_tab("fast")
        assert built_route.tab_is_active("fast")

        fast_price = built_route.get_price_text()
        fast_time = built_route.get_time_text()

        assert (optimal_price, optimal_time) != (fast_price, fast_time)

    @allure.title("В режиме Свой становятся доступны все типы передвижения")
    def test_custom_route_mode_activates_transport_types(self, built_route):
        built_route.select_route_tab("custom")

        assert built_route.tab_is_active("custom")
        for transport_key in CUSTOM_TRANSPORT_KEYS:
            assert built_route.transport_type_is_enabled(transport_key)

    @allure.title("Для маршрута Быстрый активна кнопка Вызвать такси")
    def test_fast_route_has_active_call_taxi_button(self, built_route):
        built_route.select_route_tab("fast")

        assert built_route.action_button_is_clickable("taxi")

    @allure.title("Для режима Свой и типа Драйв активна кнопка Забронировать")
    def test_custom_drive_route_has_active_book_button(self, built_route):
        built_route.select_route_tab("custom")
        built_route.select_transport_type("drive")

        assert built_route.tab_is_active("custom")
        assert built_route.transport_type_is_active("drive")
        assert built_route.action_button_is_clickable("drive")
