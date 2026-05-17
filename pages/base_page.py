from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from utils.config import Config

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.TIMEOUT)
        self.base_url = Config.BASE_URL
    
    @allure.step("Открыть URL: {url}")
    def open(self, url):
        full_url = url if url.startswith("http") else self.base_url + url.lstrip("/")
        self.driver.get(full_url)
    
    
    @allure.step("Найти элемент: {locator}")
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    
    @allure.step("Найти все элементы: {locator}")
    def find_elements(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )
    
    @allure.step("Клик по элементу: {locator}")
    def click(self, locator, timeout=10):
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.execute_script("arguments[0].click();", element)
    
    @allure.step("Ввести текст '{text}' в поле: {locator}")
    def input_text(self, locator, text, timeout=10):
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)
    
    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator, timeout=10):
        return self.find_element(locator, timeout).text
    
    @allure.step("Ждать видимости элемента: {locator}")
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    @allure.step("Ждать кликабельности элемента: {locator}")
    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        
    @allure.step("Ждать исчезновения элемента: {locator}")
    def wait_for_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Проверить видимость элемента: {locator}")
    def is_element_visible(self, locator, timeout=3):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except:
            return False
            
    @allure.step("Проверить наличие элемента: {locator}")
    def is_element_present(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except:
            return False

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url
        
    @allure.step("Проверить URL содержит: {substring}")
    def url_contains(self, substring):
        return substring in self.get_current_url()
    
    @allure.step("Выполнить JavaScript: {script}")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)
    
    @allure.step("Обновить страницу")
    def refresh(self):
        self.driver.refresh()