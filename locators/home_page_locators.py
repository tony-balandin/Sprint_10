from selenium.webdriver.common.by import By


class HomePageLocators:
    FROM_INPUT = (By.ID, "from")
    TO_INPUT = (By.ID, "to")

    TYPE_PICKER = (By.CSS_SELECTOR, ".type-picker.shown")
    RESULTS_CONTAINER = (By.CSS_SELECTOR, ".type-picker.shown .results-container")
    RESULTS_TEXT = (By.CSS_SELECTOR, ".type-picker.shown .results-container .text")
    RESULTS_DURATION = (By.CSS_SELECTOR, ".type-picker.shown .results-container .duration")

    CALL_TAXI_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'results-container')]//button[normalize-space()='Вызвать такси']",
    )
    BOOK_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'results-container')]//button[normalize-space()='Забронировать']",
    )

    @staticmethod
    def route_mode_by_text(text):
        return (
            By.XPATH,
            f"//div[contains(@class,'modes-container')]//div[contains(@class,'mode') and normalize-space()='{text}']",
        )

    @staticmethod
    def active_route_mode_by_text(text):
        return (
            By.XPATH,
            f"//div[contains(@class,'modes-container')]//div[contains(@class,'mode') and contains(@class,'active') and normalize-space()='{text}']",
        )

    @staticmethod
    def transport_type_by_index(index):
        return (
            By.XPATH,
            f"(//div[contains(@class,'types-container')]//div[contains(@class,'type')])[{index}]",
        )

    DRIVE_TYPE = (By.CSS_SELECTOR, ".types-container .type.drive")
    ACTIVE_DRIVE_TYPE = (By.CSS_SELECTOR, ".types-container .type.drive.active")
