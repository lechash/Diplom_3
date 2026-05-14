import random
import string
import re
import allure
from faker import Faker
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import Config

fake = Faker('ru_RU')


class Utils:
    # Генерация тестовых данных
    
    @staticmethod
    def generate_random_email(domain: str = "stellar-test.com") -> str:
        username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
        return f"{username}@{domain}"

    @staticmethod
    def generate_random_password(length: int = 12) -> str:
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        return ''.join(random.choices(chars, k=length))

    @staticmethod
    def generate_random_name() -> str:
        return fake.first_name()

    @staticmethod
    def generate_test_user() -> dict:
        return {
            "email": Utils.generate_random_email(),
            "password": Utils.generate_random_password(),
            "name": Utils.generate_random_name()
        }

    @staticmethod
    def generate_ingredient_ids(ingredients_list: list, count: int = 3) -> list:
        if not ingredients_list or count <= 0:
            return []
        ids = [ing['_id'] for ing in ingredients_list if '_id' in ing]
        return random.sample(ids, min(count, len(ids)))

    @staticmethod
    def normalize_order_number(number: str) -> str:
        digits = "".join(filter(str.isdigit, str(number)))
        return str(int(digits)) if digits else number


class UIAuthHelper:
    # Хелпер для UI-авторизации — выносит повторяющиеся шаги в один метод
    
    @staticmethod
    def _is_on_login_page(driver) -> bool:
        return "/login" in driver.current_url

    @staticmethod
    def _is_on_main_page(driver) -> bool:
        return "/" in driver.current_url and "/login" not in driver.current_url and "/account" not in driver.current_url

    @staticmethod
    @allure.step("UI-авторизация: {email}")
    def login_via_ui(driver, email: str, password: str, wait_for_main: bool = True):
        #  Авторизует пользователя через интерфейс
        
        from pages.auth_page import AuthPage
        from locators.account_locators import AccountLocators
        
        # Если мы не на странице логина — переходим на неё
        if not UIAuthHelper._is_on_login_page(driver):
            driver.get(Config.BASE_URL + "login")
        
        # Выполняем авторизацию
        auth = AuthPage(driver)
        auth.login(email, password)
        
        # Ожидаем успешного редиректа
        if wait_for_main:
            WebDriverWait(driver, Config.TIMEOUT).until(
                lambda d: UIAuthHelper._is_on_main_page(d),
                message=f"Таймаут ожидания главной страницы после авторизации. URL: {driver.current_url}"
            )
    
    @staticmethod
    @allure.step("UI-выход из аккаунта")
    def logout_via_ui(driver):
        #  Выполняет выход из аккаунта через интерфейс
        # Ожидает редиректа на страницу авторизации
        
        from pages.personal_account import PersonalAccountPage
        from locators.account_locators import AccountLocators
        
        # Переходим в ЛК, если мы не там
        if "/account" not in driver.current_url:
            from pages.main_page import MainPage
            main = MainPage(driver)
            main.go_to_account()
            # Если редирект на логин — значит не авторизован, выход не нужен
            if "/login" in driver.current_url:
                return
        
        # Выполняем выход
        account = PersonalAccountPage(driver)
        account.logout()
        
        # Ждём редиректа на логин
        WebDriverWait(driver, Config.TIMEOUT).until(
            lambda d: "/login" in d.current_url,
            message="Таймаут ожидания страницы авторизации после выхода"
        )


class UIOrderHelper:
    # Хелпер для сборки и оформления заказа через интерфейс
    
    @staticmethod
    @allure.step("Сборка бургера: булка, соус, начинка")
    def assemble_burger(main_page, ingredients: list) -> dict:
        # Добавляет в конструктор по одному ингредиенту каждого типа

        selected = {}
        
        for ing_type in ['bun', 'sauce', 'main']:
            ingredient = next((i for i in ingredients if i['type'] == ing_type), None)
            if ingredient:
                el = main_page.get_ingredient_by_name(ingredient['name'])
                if el:
                    main_page.drag_ingredient_to_constructor(el)
                    selected[ing_type] = ingredient
        
        return selected
    
    @staticmethod
    @allure.step("Оформление заказа и получение номера")
    def place_order_and_get_number(main_page, timeout: int = 30) -> str:
        # Нажимает 'Оформить заказ' и возвращает реальный номер заказа
        
        order_modal = main_page.click_order_button()
        order_number = order_modal.wait_for_real_order_number(timeout=timeout)
        return Utils.normalize_order_number(order_number)