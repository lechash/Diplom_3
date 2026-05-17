import allure
import pytest
from pages.main_page import MainPage
from utils.helpers import UIOrderHelper
from utils.api_helpers import ApiHelper

@allure.feature("Конструктор бургеров")
class TestBurgerConstructor:
            
    @allure.story("Навигация")
    @allure.title("TC-CON-01: Главная страница загружается и содержит ингредиенты")
    def test_constructor_navigation(self, main_page):
        with allure.step("Открытие главной страницы"):
            main_page.open()
            
        with allure.step("Проверка загрузки ингредиентов"):
            assert main_page.are_ingredients_loaded(), "Ингредиенты не загрузились"
            
    @allure.story("Работа с ингредиентами")
    @allure.title("TC-CON-02: Открытие модального окна ингредиента")
    @pytest.mark.parametrize("ingredient_type", ["bun", "sauce", "main"])
    def test_ingredient_modal_by_type(self, main_page, ingredients, ingredient_type):
        # Отдельный тест для каждого типа ингредиента
        with allure.step("Открытие главной страницы"):
            main_page.open()
            
        # Фильтруем ингредиенты нужного типа
        typed_ingredients = [i for i in ingredients if i['type'] == ingredient_type]
            
        ingredient = typed_ingredients[0]
        ingredient_el = main_page.get_ingredient_by_name(ingredient['name'])
                
        with allure.step(f"Клик по ингредиенту: {ingredient['name']}"):
            modal = main_page.click_ingredient(ingredient_el)
            
        with allure.step("Проверка открытия модального окна"):
            assert modal.is_open(), "Модальное окно не открылось"
            
    @allure.story("Работа с ингредиентами")
    @allure.title("TC-CON-03: Закрытие модального окна ингредиента")
    def test_modal_close(self, main_page, ingredients):
        with allure.step("Открытие главной страницы"):
            main_page.open()
           
        ingredient = ingredients[0]
        ingredient_el = main_page.get_ingredient_by_name(ingredient['name'])
        
        with allure.step("Открытие и закрытие модалки"):
            modal = main_page.click_ingredient(ingredient_el)
            modal.close()
            
        with allure.step("Проверка закрытия"):
            assert modal.is_closed(), "Модальное окно не закрылось"
            
    @allure.story("Добавление в заказ")
    @allure.title("TC-CON-04: Счетчик ингредиента увеличивается при добавлении")
    def test_ingredient_counter(self, main_page, ingredients):
        with allure.step("Открытие главной страницы"):
            main_page.open()
            
        ingredient = ingredients[0]
        ingredient_el = main_page.get_ingredient_by_name(ingredient['name'])
        
        with allure.step("Получение начального значения счетчика"):
            initial_count = main_page.get_ingredient_counter_value(ingredient_el)
            
        with allure.step("Добавление ингредиента в конструктор"):
            main_page.drag_ingredient_to_constructor(ingredient_el)
            
        with allure.step("Проверка увеличения счетчика"):
            final_count = main_page.get_ingredient_counter_value(ingredient_el)
            assert final_count > initial_count, f"Счетчик не увеличился: было {initial_count}, стало {final_count}"
            
    @allure.story("Оформление заказа")
    @allure.title("TC-CON-05: Оформление заказа авторизованным пользователем")
    def test_order_creation(self, main_page, ui_logged_in_user, ingredients):
        with allure.step("Открытие главной страницы"):
            main_page.open()

            # Создаём тестовый заказ через API, чтобы на странице были ингредиенты
            api = ApiHelper()
            api.login(ui_logged_in_user['email'], ui_logged_in_user['password'])
            api.get_ingredients()  
        
        with allure.step("Сборка бургера через хелпер"):
            # Используем хелпер вместо ручного цикла
            UIOrderHelper.assemble_burger(main_page, ingredients)
    
        with allure.step("Оформление заказа через хелпер"):
            # Используем хелпер для получения номера
            order_number = UIOrderHelper.place_order_and_get_number(main_page)
        
        with allure.step("Проверка номера заказа"):
            assert order_number.isdigit(), f"Номер заказа не является числом: {order_number}"