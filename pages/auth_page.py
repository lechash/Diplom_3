import allure
from pages.base_page import BasePage
from locators.account_locators import AccountLocators

class AuthPage(BasePage):

    @allure.step("Авторизация")
    def login(self, email, password):
        self.input_text(AccountLocators.LOGIN_EMAIL_FIELD, email)
        self.input_text(AccountLocators.LOGIN_PASSWORD_FIELD, password)
        self.click(AccountLocators.LOGIN_BUTTON)
        return self

    @allure.step("Переход на страницу восстановления, клик по ссылке 'Восстановить пароль'")
    def click_forgot_password_link(self) -> 'AuthPage':
        self.click(AccountLocators.FORGOT_PASSWORD_LINK)
        self.wait.until(lambda driver: "/forgot-password" in driver.current_url)
        return self
    
    @allure.step("Ввод email для восстановления пароля")
    def submit_recovery_email(self, email: str) -> 'AuthPage':
        self.input_text(AccountLocators.RECOVERY_EMAIL, email)
        self.click(AccountLocators.RECOVERY_SUBMIT)
        # Ожидаем перехода на страницу reset-password
        self.wait.until(lambda d: "/reset-password" in d.current_url)
        return self
    
    @allure.step("Клик по иконке показа пароля")
    def toggle_password_visibility(self) -> 'AuthPage':
        self.click(AccountLocators.PASSWORD_TOGGLE)
        return self
    
    @allure.step("Проверка активации поля пароля")
    def is_password_field_active_after_toggle(self) -> bool:
        try:
            def field_type_is_text(driver):
                field = self.find_element(AccountLocators.LOGIN_PASSWORD_FIELD, timeout=3)
                field_type = field.get_attribute("type")
                return field_type == "text"
            
            self.wait.until(field_type_is_text)
            return True
        except Exception:
            return False
    
    @allure.step("Проверка: на странице восстановления")
    def is_on_recovery_page(self) -> bool:
        return "/forgot-password" in self.get_current_url()
    
    @allure.step("Проверка: на странице сброса пароля")
    def is_on_reset_page(self) -> bool:
        return "/reset-password" in self.get_current_url()
              
    @allure.step("Проверка: на странице входа")
    def is_on_login_page(self) -> bool:
        return "/login" in self.get_current_url()