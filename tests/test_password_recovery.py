import allure
import pytest
from pages.auth_page import AuthPage
from utils.helpers import Utils

@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    
    @allure.story("Переход на страницу восстановления")
    @allure.title("TC-PR-01: Клик по 'Восстановить пароль' открывает страницу forgot-password")
    def test_recovery_page_open(self, auth_page):
        with allure.step("Открыть страницу авторизации"):
            auth_page.open("/login")
        
        with allure.step("Клик по ссылке 'Восстановить пароль'"):
            auth_page.click_forgot_password_link()
        
        with allure.step("Проверка перехода на страницу восстановления"):
            assert auth_page.is_on_recovery_page(), "Не произошел переход на /forgot-password"

    @allure.story("Отправка запроса на восстановление")
    @allure.title("TC-PR-02: Ввод почты и клик по кнопке «Восстановить»")
    def test_recovery_email_submit(self, auth_page):
        email = Utils.generate_random_email()
        
        with allure.step("Открыть страницу авторизации и перейти к восстановлению"):
            auth_page.open("/login")
            auth_page.click_forgot_password_link()
            
        with allure.step(f"Ввод email: {email} и отправка формы"):
            auth_page.submit_recovery_email(email)
            
        with allure.step("Проверка перехода на страницу сброса пароля"):
            # Ожидаем либо URL /reset-password, либо появление сообщения об успехе
            assert auth_page.is_on_reset_page(), "Не произошел переход на /reset-password"

    @allure.story("Интерактивность формы")
    @allure.title("TC-PR-03: Клик по иконке глаза меняет тип поля password на text")
    def test_password_toggle(self, auth_page):
        with allure.step("Открыть страницу авторизации"):
            auth_page.open("/login")
        
        with allure.step("Клик по иконке показа пароля"):
            auth_page.toggle_password_visibility()
        
        with allure.step("Проверка активации поля пароля"):
            assert auth_page.is_password_field_active_after_toggle()