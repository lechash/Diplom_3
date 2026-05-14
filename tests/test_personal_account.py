import allure
import pytest
from pages.main_page import MainPage
from pages.personal_account import PersonalAccountPage
from utils.helpers import UIAuthHelper, Utils
from locators.main_page_locators import MainPageLocators

@allure.feature("Личный кабинет")
class TestPersonalAccount:
    # Тесты функционала личного кабинета
    
    @allure.story("Доступ к личному кабинету")
    @allure.title("TC-PA-01: Переход в личный кабинет после авторизации")
    def test_account_access(self, main_page, ui_logged_in_user):
        # Проверяет, что авторизованный пользователь может перейти в ЛК и попадает на страницу профиля
        
        with allure.step("Переход в личный кабинет через хедер"):
            # Пользователь уже авторизован благодаря фикстуре ui_logged_in_user
            account_page = main_page.go_to_account()

        with allure.step("Ожидание загрузки страницы личного кабинета"):
            main_page.wait.until(
                lambda d: "/account" in d.current_url and "/login" not in d.current_url,
                message=f"Таймаут ожидания страницы ЛК. Текущий URL: {main_page.get_current_url()}"
            )

        with allure.step("Проверка: открыта страница личного кабинета"):
            assert "/account" in main_page.get_current_url() and "/login" not in main_page.get_current_url(), (
                f"Ожидался URL содержащий /account, получен: {main_page.get_current_url()}"
            )

    @allure.story("История заказов")
    @allure.title("TC-PA-02: Переход в раздел 'История заказов'")
    def test_order_history_access(self, main_page, ui_logged_in_user):
        # Проверяет навигацию: ЛК → История заказов
        
        with allure.step("Переход в личный кабинет"):
            main_page.go_to_account()
            # Ждем входа в раздел аккаунта
            main_page.wait.until(
                lambda d: "/account" in d.current_url and "/login" not in d.current_url,
                message="Таймаут ожидания страницы личного кабинета"
            )
            
        with allure.step("Переход в историю заказов"):
            account = PersonalAccountPage(main_page.driver)
            account.go_to_order_history() # Используем алиас метода
            
        with allure.step("Ожидание перехода на страницу истории"):
            main_page.wait.until(
                lambda d: "/order-history" in d.current_url,
                message="Таймаут ожидания страницы истории заказов"
            )
        
        with allure.step("Проверка: открыта страница истории заказов"):
            assert "/account/order-history" in main_page.get_current_url(), (
                f"Не открылась страница истории заказов. Текущий URL: {main_page.get_current_url()}"
            )

    @allure.story("Выход из аккаунта")
    @allure.title("TC-PA-03: Выход из аккаунта")
    def test_logout(self, main_page, ui_logged_in_user):
        # Проверяет, что кнопка 'Выход' корректно завершает сессию и перенаправляет на страницу авторизации
        
        with allure.step("Переход в личный кабинет"):
            main_page.go_to_account()
            main_page.wait.until(
                lambda d: "/account" in d.current_url and "/login" not in d.current_url,
                message="Таймаут ожидания страницы личного кабинета"
            )
            
        with allure.step("Выполнение выхода из аккаунта"):
            account = PersonalAccountPage(main_page.driver)
            account.logout()
            
        with allure.step("Ожидание редиректа на страницу авторизации"):
            main_page.wait.until(
                lambda driver: "/login" in driver.current_url,
                message="Таймаут ожидания редиректа на /login"
            )
    
        with allure.step("Проверка: пользователь вышел (редирект на /login)"):
            assert main_page.url_contains("/login"), (
                f"Не произошел редирект на страницу входа. Текущий URL: {main_page.get_current_url()}"
            )