import allure
import re
from pages.base_page import BasePage
from locators.account_locators import AccountLocators
from utils.config import URLs

class PersonalAccountPage(BasePage):
    def open(self) -> 'PersonalAccountPage':
        return super().open("/account/profile")

    @allure.step("Переход в раздел 'История заказов'")
    def click_order_history(self):
        self.click(AccountLocators.ORDER_HISTORY_LINK)
        self.wait.until(lambda d: "/order-history" in d.current_url)

    # Алиас для совместимости с тестами, которые используют go_to_order_history
    def go_to_order_history(self):
        return self.click_order_history()
    
    @allure.step("Выход из аккаунта")
    def logout(self):
        self.click(AccountLocators.LOGOUT_BUTTON)
        
    @allure.step("Получение номеров заказов из истории")
    def get_order_numbers_from_history(self) -> list:
        order_items = self.find_elements(AccountLocators.HISTORY_ORDER_ITEM)
        numbers = []
        for item in order_items:
            try:
                num_text = item.text
                # Ищем последовательности цифр длиной от 4 символов (номера заказов)
                found = re.findall(r'\d{4,}', num_text)
                if found:
                    # Нормализуем номер (убираем ведущие нули, если есть)
                    numbers.append(str(int(found[0])))
            except:
                continue
        return numbers
   
    @allure.step("Проверка: на странице профиля ЛК")
    def is_on_profile_page(self) -> bool:
        return "/account" in self.get_current_url() and "/login" not in self.get_current_url()