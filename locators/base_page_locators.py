from selenium.webdriver.common.by import By


class BasePageLocators:
    SPINNER = (By.XPATH, "//*[contains(@class, 'spinner') or contains(@class, 'loader')]")
