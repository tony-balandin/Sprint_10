import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_all_present(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        with allure.step(f"Клик по элементу: {locator}"):
            self.find_clickable(locator).click()

    def fill_input(self, locator, value):
        with allure.step(f"Заполнение поля значением: {value}"):
            element = self.find_visible(locator)
            self.driver.execute_script("arguments[0].focus();", element)
            element.clear()
            element.send_keys(Keys.COMMAND, "a")
            element.send_keys(Keys.CONTROL, "a")
            element.send_keys(Keys.BACKSPACE)
            element.send_keys(value)

    def get_text(self, locator):
        return self.find_visible(locator).text

    def is_visible(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_clickable(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
            return True
        except TimeoutException:
            return False

    def hover(self, locator):
        with allure.step(f"Наведение на элемент: {locator}"):
            element = self.find_visible(locator)
            ActionChains(self.driver).move_to_element(element).perform()

    def hover_on_element(self, element):
        with allure.step("Наведение на уже найденный элемент"):
            ActionChains(self.driver).move_to_element(element).perform()

    def wait_text_in_element(self, locator, text):
        self.wait.until(EC.text_to_be_present_in_element(locator, text))

    def get_attribute(self, locator, attribute_name):
        return self.find_visible(locator).get_attribute(attribute_name)
