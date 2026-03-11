import allure
import pytest


@allure.epic("Яндекс.Маршруты")
@allure.feature("Отрисовка маршрута")
@pytest.mark.ui
@pytest.mark.route
class TestRouteRendering:
    @allure.title("На карте отображаются две точки маршрута")
    def test_route_points_are_displayed_for_two_different_addresses(self, home_page):
        home_page.build_route("Хамовнический вал, 34", "Зубовский бульвар, 37")

        assert home_page.map_has_two_route_points()
