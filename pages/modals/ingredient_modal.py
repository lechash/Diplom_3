import allure
from pages.base_page import BasePage
from locators.modal_locators import ModalLocators

class IngredientModal(BasePage):
    @allure.step("Проверка: модалка ингредиента открыта")
    def is_open(self) -> bool:
        return self.is_element_visible(ModalLocators.INGREDIENT_TITLE)
    
    @allure.step("Проверка: модалка закрыта")
    def is_closed(self) -> bool:
        try:
            self.wait_for_invisible(ModalLocators.MODAL_OVERLAY, timeout=5)
            return True
        except:
            return False
    
    @allure.step("Закрытие модалки ингредиента")
    def close(self):
        self.click(ModalLocators.CLOSE_BUTTON)
        self.wait_for_invisible(ModalLocators.MODAL_OVERLAY)
        return self
    
    @allure.step("Получение названия ингредиента в модалке")
    def get_ingredient_name(self) -> str:
        return self.get_text(ModalLocators.INGREDIENT_NAME)