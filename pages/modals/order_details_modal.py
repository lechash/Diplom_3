import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from locators.modal_locators import ModalLocators

class OrderDetailsModal(BasePage):
    @allure.step("Проверка: модалка заказа открыта")
    def is_open(self) -> bool:
        return self.is_element_present(ModalLocators.ORDER_NUMBER)
    
    @allure.step("Закрытие модалки заказа")
    def close(self):
        self.click(ModalLocators.CLOSE_BUTTON)
        self.wait_for_invisible(ModalLocators.MODAL_OVERLAY)
        return self
    
    @allure.step("Получение номера заказа из модалки")
    def get_order_number(self) -> str:
        return self.get_text(ModalLocators.ORDER_NUMBER).strip()
    
    @allure.step("Ожидание реального номера заказа (не 9999)")
    def wait_for_real_order_number(self, timeout: int = 30) -> str:
        def order_is_real(driver):
            text = self.get_text(ModalLocators.ORDER_NUMBER).strip()
            return text and text != "9999" and text.isdigit()
        WebDriverWait(self.driver, timeout).until(order_is_real)
        return self.get_order_number()