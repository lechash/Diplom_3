import random
import string
import allure
from faker import Faker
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
    def normalize_order_number(number: str) -> str:
        digits = "".join(filter(str.isdigit, str(number)))
        return str(int(digits)) if digits else number


class UIOrderHelper:
    # Хелпер для сборки и оформления заказа 
    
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


