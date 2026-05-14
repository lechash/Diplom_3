import allure
import pytest
from pages.feed_page import FeedPage
from pages.personal_account import PersonalAccountPage
from pages.main_page import MainPage
from pages.modals.order_details_modal import OrderDetailsModal
from utils.api_helpers import ApiHelper
from utils.helpers import UIAuthHelper, UIOrderHelper, Utils
from locators.feed_page_locators import FeedPageLocators
from locators.main_page_locators import MainPageLocators

@allure.feature("Лента заказов")
class TestFeed:
            
    @allure.story("Навигация")
    @allure.title("TC-FEED-01: Переход на страницу 'Лента заказов'")
    def test_feed_page_open(self, feed_page):
        with allure.step("Открытие страницы ленты заказов"):
            feed_page.open()
            
        with allure.step("Проверка заголовка и URL"):
            assert feed_page.is_on_feed_page(), "Страница ленты заказов не открылась корректно"
            
    @allure.story("Детали заказа")
    @allure.title("TC-FEED-02: Открытие модального окна заказа")
    def test_order_details_modal(self, feed_page):
        with allure.step("Открытие страницы ленты"):
            feed_page.open()
            
        with allure.step("Клик по первой карточке заказа"):
            cards = feed_page.find_elements(FeedPageLocators.ORDER_CARD)
            if not cards:
                pytest.skip("Нет заказов в ленте для проверки модалки")
            
            feed_page.click_order_card(index=0)

        with allure.step('Проверка открытия модального окна'):
            details_modal = OrderDetailsModal(feed_page.driver)
            assert details_modal.is_open(), "Модальное окно с деталями заказа не открылось" 

    @allure.story("Синхронизация заказов")
    @allure.title("TC-FEED-03: Заказ из ЛК отображается в общей ленте")
    def test_order_synchronization(self, main_page, feed_page, ui_logged_in_user, ingredients):
        user = ui_logged_in_user
        
        # Создаем заказ через API
        api = ApiHelper()
        api.login(user['email'], user['password'])
    
        ingredient_ids = (
            api.get_ingredient_ids_by_type('bun', 1) + 
            api.get_ingredient_ids_by_type('sauce', 1) + 
            api.get_ingredient_ids_by_type('main', 1)
        )
    
        if not all(ingredient_ids):
            pytest.skip("Не удалось получить все типы ингредиентов")

        response = api.create_order(ingredient_ids)
        order_number = Utils.normalize_order_number(str(response['order']['number']))
    
        with allure.step("Переход в личный кабинет"):
            main_page.go_to_account()
            main_page.wait.until(lambda d: "/account/profile" in d.current_url)
        
        with allure.step("Переход в историю заказов"):
            account = PersonalAccountPage(main_page.driver)
            account.go_to_order_history()
        
        with allure.step("Проверка наличия заказа в истории ЛК"):
            history_numbers = account.get_order_numbers_from_history()
            # Нормализуем найденные номера для сравнения
            normalized_history = [Utils.normalize_order_number(n) for n in history_numbers]
            assert order_number in normalized_history, \
                f"Заказ {order_number} не найден в истории заказов ЛК. Найдено: {normalized_history}"
        
        with allure.step("Проверка наличия заказа в общей ленте"):
            feed_page.open()
            feed_numbers = feed_page.get_all_visible_order_numbers()
            assert order_number in feed_numbers, \
                f"Заказ {order_number} не найден в общей ленте. Доступные: {feed_numbers}"
            
    @allure.story("Статистика")
    @allure.title("TC-FEED-04: Счетчики заказов увеличиваются при создании нового заказа")
    def test_order_counters(self, main_page, feed_page, ui_logged_in_user, ingredients):
    
        with allure.step("Открытие ленты заказов и получение начальных значений"):
            feed_page.open()
            initial_total = feed_page.get_total_orders_count()
            initial_today = feed_page.get_today_orders_count()
        
        with allure.step("Сборка и оформление заказа на главной"):
            main_page.open()
            main_page.wait_for_clickable(MainPageLocators.ORDER_BUTTON, timeout=15)
            
            # Используем хелпер для сборки
            UIOrderHelper.assemble_burger(main_page, ingredients)
            
            # Используем хелпер для оформления (номер нам тут не важен, главное факт создания)
            UIOrderHelper.place_order_and_get_number(main_page)
        
        with allure.step("Переход в ленту заказов и проверка новых значений"):
            feed_page.open()
            main_page.driver.refresh() 
        
            new_total = feed_page.get_total_orders_count()
            new_today = feed_page.get_today_orders_count()

        with allure.step("Ассерты"):
            assert new_total > initial_total, f"Общий счетчик не увеличился. Было: {initial_total}, стало: {new_total}"
            assert new_today >= initial_today, f"Счетчик за сегодня не увеличился. Было: {initial_today}, стало: {new_today}"

    @allure.story("Статус заказа")
    @allure.title("TC-FEED-05: Новый заказ появляется в статусе 'В работе'")
    def test_order_in_progress(self, main_page, feed_page, ui_logged_in_user, ingredients):
        with allure.step("Открытие главной страницы"):
            main_page.open()
            main_page.wait_for_clickable(MainPageLocators.ORDER_BUTTON, timeout=15)

        with allure.step("Сборка и оформление заказа"):
            # Используем хелпер для сборки
            UIOrderHelper.assemble_burger(main_page, ingredients)
            
            # Получаем номер заказа через хелпер
            order_number = UIOrderHelper.place_order_and_get_number(main_page)
    
        with allure.step("Переход в ленту заказов и ожидание заказа в работе"):
            feed_page.open()
        
            # Ждем появления в секции "В работе"
            feed_page.wait_for_order_in_progress(order_number, timeout=90)
        
            in_progress_numbers = feed_page.get_in_progress_order_numbers()
            assert order_number in in_progress_numbers, \
                f"Заказ {order_number} не появился в 'В работе'. Доступные: {in_progress_numbers}"