import allure
from pages.base_page import BasePage
from locators.account_locators import AccountLocators
from utils.config import URLs, Settings

class AuthPage(BasePage):

    @allure.step("Открыть страницу авторизации")
    def open(self) -> 'AuthPage':
        super().open(URLs.LOGIN)
        return self

    @allure.step("Авторизация")
    def login(self, email, password):
        self.input_text(AccountLocators.LOGIN_EMAIL_FIELD, email)
        self.input_text(AccountLocators.LOGIN_PASSWORD_FIELD, password)
        self.click(AccountLocators.LOGIN_BUTTON)

    @allure.step("Проверка: на странице авторизации")
    def _is_on_login_page(self) -> bool:
        return URLs.LOGIN in self.get_current_url()


    @allure.step("Ожидание смены URL (исключая указанные)")
    def wait_for_url_change(self, exclude_urls: list = None, timeout: int = None) -> bool:
        if timeout is None:
            timeout = Settings.TIMEOUT
        if exclude_urls is None:
            exclude_urls = []
            
        def url_changed(driver):
            current = self.get_current_url()
            return not any(excl in current for excl in exclude_urls)
        
        return self.wait.until(url_changed, message=f"Таймаут ожидания смены URL. Исключаемые: {exclude_urls}")


    @allure.step("Переход на страницу восстановления, клик по ссылке 'Восстановить пароль'")
    def click_forgot_password_link(self):
        self.click(AccountLocators.FORGOT_PASSWORD_LINK)
        self.wait.until(lambda driver: URLs.FORGOT_PASSWORD in driver.current_url)
        
    
    @allure.step("Ввод email для восстановления: {email}")
    def submit_recovery_email(self, email: str):
        self.input_text(AccountLocators.RECOVERY_EMAIL, email)
        self.click(AccountLocators.RECOVERY_SUBMIT)
        self.wait.until(lambda d: URLs.RESET_PASSWORD in d.current_url)

    @allure.step("Клик по иконке показа/скрытия пароля")
    def toggle_password_visibility(self):
        self.click(AccountLocators.PASSWORD_TOGGLE)
        
    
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