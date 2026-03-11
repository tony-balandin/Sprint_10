from selenium.webdriver.common.by import By


class TaxiOrderPageLocators:
    TARIFF_PICKER = (By.CSS_SELECTOR, ".tariff-picker.shown")
    TARIFF_CARDS = (By.CSS_SELECTOR, ".tariff-cards .tcard")
    ACTIVE_TARIFF = (By.CSS_SELECTOR, ".tariff-cards .tcard.active")
    ACTIVE_TARIFF_PRICE = (By.CSS_SELECTOR, ".tariff-cards .tcard.active .tcard-price")
    TARIFF_INFO_BUTTONS = (By.CSS_SELECTOR, ".tariff-cards .tcard .tcard-i")

    PHONE_BUTTON = (By.CSS_SELECTOR, ".form .np-button")
    PAYMENT_BUTTON = (By.CSS_SELECTOR, ".form .pp-button")
    COMMENT_INPUT = (By.ID, "comment")
    REQUIREMENTS_BLOCK = (By.CSS_SELECTOR, ".form .reqs")

    NOTEBOOK_SWITCH = (
        By.XPATH,
        "//div[contains(@class,'r-sw-label') and normalize-space()='Столик для ноутбука']/ancestor::div[contains(@class,'r-sw-container')]//input[@type='checkbox']",
    )
    ORDER_BUTTON = (
        By.XPATH,
        "//button[contains(@class,'smart-button')]//span[normalize-space()='Ввести номер и заказать']/ancestor::button",
    )

    PHONE_MODAL_TITLE = (
        By.XPATH,
        "//div[contains(@class,'section') and contains(@class,'active')]//div[contains(@class,'head') and normalize-space()='Введите номер телефона']",
    )
    PHONE_INPUT = (By.ID, "phone")
    PHONE_NEXT_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'section') and contains(@class,'active')]//button[@type='submit' and normalize-space()='Далее']",
    )

    SMS_MODAL_TITLE = (
        By.XPATH,
        "//div[contains(@class,'section') and contains(@class,'active')]//div[contains(@class,'head') and contains(.,'код')]")
    SMS_CODE_INPUT = (By.ID, "code")
    SMS_CONFIRM_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'section') and contains(@class,'active')]//button[@type='submit' and normalize-space()='Подтвердить']",
    )

    ORDER_BODY = (By.CSS_SELECTOR, ".order-body")
    SEARCH_CAR_TITLE = (
        By.XPATH,
        "//div[contains(@class,'order-header-title') and normalize-space()='Поиск машины']",
    )
    ORDER_TIMER = (By.CSS_SELECTOR, ".order-header-time")

    DETAILS_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'order-btn-group')]//div[normalize-space()='Детали']/ancestor::div[contains(@class,'order-btn-group')]//button",
    )
    CANCEL_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'order-btn-group')]//div[normalize-space()='Отменить']/ancestor::div[contains(@class,'order-btn-group')]//button",
    )

    ORDER_DETAILS = (By.CSS_SELECTOR, ".order-details")
    ADDRESS_FROM = (
        By.XPATH,
        "//div[contains(@class,'order-details-row')]//div[contains(@class,'o-d-sh') and normalize-space()='Адрес подачи']/preceding-sibling::div[contains(@class,'o-d-h')]",
    )
    ADDRESS_TO = (
        By.XPATH,
        "//div[contains(@class,'order-details-row')]//div[contains(@class,'o-d-sh') and normalize-space()='Адрес назначения']/preceding-sibling::div[contains(@class,'o-d-h')]",
    )
    PAYMENT_VALUE = (
        By.XPATH,
        "//div[contains(@class,'order-details-row')]//div[contains(@class,'o-d-sh') and normalize-space()='Способ оплаты']/preceding-sibling::div[contains(@class,'o-d-h')]",
    )
    MORE_ABOUT_TRIP_HEADER = (
        By.XPATH,
        "//div[contains(@class,'order-details-row')]//div[contains(@class,'o-d-h') and normalize-space()='Еще про поездку']",
    )
    TRIP_INFO_VALUE = (
        By.XPATH,
        "//div[contains(@class,'order-details-row')]//div[contains(@class,'o-d-h') and normalize-space()='Еще про поездку']/following-sibling::div[contains(@class,'o-d-sh')]",
    )

    SUCCESS_ORDER_TITLE = (
        By.XPATH,
        "//div[contains(@class,'order-header-title') and contains(.,'и приедет')]",
    )
    CAR_NUMBER = (By.CSS_SELECTOR, ".order-number .number")
    DRIVER_NAME = (
        By.XPATH,
        "(//div[contains(@class,'order-btn-group')]//div[normalize-space()='Отменить']/ancestor::div[contains(@class,'order-buttons')]//div[contains(@class,'order-btn-group')]//div[normalize-space()][1])[1]",
    )
    DRIVER_RATING = (By.CSS_SELECTOR, ".order-btn-rating")

    @staticmethod
    def tariff_card_by_title(title):
        return (
            By.XPATH,
            f"//div[contains(@class,'tcard')]//div[contains(@class,'tcard-title') and normalize-space()='{title}']/ancestor::div[contains(@class,'tcard')]",
        )

    @staticmethod
    def tariff_tooltip_by_title(title):
        return (
            By.XPATH,
            f"//div[contains(@class,'i-floating')]//div[contains(@class,'i-title') and normalize-space()='{title}']/ancestor::div[contains(@class,'i-floating')]",
        )
