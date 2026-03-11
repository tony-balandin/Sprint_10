import allure
import pytest

from data import SAME_ADDRESS


@allure.epic("Яндекс.Маршруты")
@allure.feature("Отрисовка блока с выбором маршрута")
@pytest.mark.ui
@pytest.mark.options
class TestRouteOptionsBlock:
    @allure.title("Блок выбора маршрута отображается для разных адресов")
    def test_route_options_block_is_displayed_for_different_addresses(self, built_route):
        assert built_route.route_options_block_is_displayed()

    @allure.title("Для одинаковых адресов в блоке есть текст про нулевой маршрут")
    def test_same_addresses_show_zero_minutes_text(self, home_page):
        home_page.build_route(SAME_ADDRESS, SAME_ADDRESS)

        assert home_page.get_results_text() == "Авто Бесплатно"
        assert home_page.get_results_duration() == "В пути 0 мин."
