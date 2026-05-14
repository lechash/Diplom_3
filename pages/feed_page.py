import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators
from locators.modal_locators import ModalLocators

class FeedPage(BasePage):
    def open(self) -> 'FeedPage':
        super().open("/feed")
        self.wait_for_element_visible(FeedPageLocators.FEED_TITLE)
        return self

    @allure.step("Получение общего количества выполненных заказов")
    def get_total_orders_count(self) -> int:
        text = self.get_text(FeedPageLocators.TOTAL_ORDERS)
        return int(text) if text.isdigit() else 0
    
    @allure.step("Получение количества заказов за сегодня")
    def get_today_orders_count(self) -> int:
        text = self.get_text(FeedPageLocators.TODAY_ORDERS)
        return int(text) if text.isdigit() else 0
  
    @allure.step("Получение всех видимых номеров заказов")
    def get_all_visible_order_numbers(self) -> list:
        # Ждём появления карточек заказов
        self.wait_for_element_visible(FeedPageLocators.ORDER_CARD, timeout=15)
    
        order_cards = self.find_elements(FeedPageLocators.ORDER_CARD)
        numbers = []
    
        for card in order_cards:
            try:
                num_el = card.find_element(*FeedPageLocators.ORDER_NUMBER)
                text = num_el.text.strip()
            
                # Очищаем текст: убираем всё, кроме цифр
                clean_number = "".join(filter(str.isdigit, text))
            
                # Преобразуем в int и обратно в str, чтобы убрать ведущие нули
                # '01969' -> 1969 -> '1969'
                if clean_number:
                    normalized_number = str(int(clean_number))
                    numbers.append(normalized_number)
                
            except Exception:
                continue
            
        return numbers
    
    @allure.step("Клик по карточке заказа")
    def click_order_card(self, index: int = 0):
        cards = self.find_elements(FeedPageLocators.ORDER_CARD)
        if cards and index < len(cards):
            self.driver.execute_script("arguments[0].click();", cards[index])
        return self
    
    @allure.step("Закрытие модалки заказа")
    def close_order_modal(self):
        self.click(ModalLocators.CLOSE_BUTTON)
        self.wait_for_invisible(ModalLocators.MODAL_OVERLAY)
        return self

    @allure.step("Получение номеров заказов из секции 'В работе'")
    def get_in_progress_order_numbers(self) -> list:
        section = self.wait_for_element_visible(FeedPageLocators.IN_PROGRESS_ORDERS_LIST)
        order_numbers = section.find_elements(*FeedPageLocators.ORDER_NUMBER)
    
        numbers = []
        for el in order_numbers:
            text = el.text.strip()
            # Извлекаем только цифры и убираем ведущие нули
            digits = "".join(filter(str.isdigit, text))
            if digits:
                # Преобразуем в int и обратно в str, чтобы убрать ведущие нули
                normalized = str(int(digits))
                numbers.append(normalized)
        return numbers

    @allure.step("Ожидание появления заказа с номером в секции 'В работе'")
    def wait_for_order_in_progress(self, order_number: str, timeout: int = 60):
        # Нормализуем ожидаемый номер
        expected_number = str(int("".join(filter(str.isdigit, str(order_number)))))
    
        def order_appeared(driver):
            # Обновляем страницу для получения актуальных данных
            driver.refresh()
            numbers = self.get_in_progress_order_numbers()
            return expected_number in numbers
    
        WebDriverWait(self.driver, timeout, poll_frequency=3).until(order_appeared)
        return self
    
    @allure.step("Проверка: на странице ленты заказов")
    def is_on_feed_page(self) -> bool:
        return "/feed" in self.get_current_url() and self.is_element_present(FeedPageLocators.FEED_TITLE)