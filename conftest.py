# ✅ Все импорты в начале файла
import pytest
import allure
from utils.driver_factory import DriverFactory
from utils.api_helpers import ApiHelper
from utils.helpers import Utils
from utils.config import Config, URLs
from pages.main_page import MainPage
from pages.auth_page import AuthPage
from pages.feed_page import FeedPage
from pages.personal_account import PersonalAccountPage

# Фикстуры инфраструктуры (API, Driver)

@pytest.fixture(scope="session")
def api_client():
    # Клиент для работы с API. Scope=session, чтобы не создавать лишние соединения при каждом тесте
    return ApiHelper()


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    # Параметризованная фикстура драйвера
    # Запускает тесты в Chrome и Firefox.
    
    browser_name = request.param
    with allure.step(f"🚀 Запуск браузера: {browser_name}"):
        driver_instance = DriverFactory.get_driver(browser_name)
        driver_instance.implicitly_wait(5)
        driver_instance.maximize_window()
        
        yield driver_instance
        
        with allure.step(f"Закрытие браузера: {browser_name}"):
            DriverFactory.quit_driver(driver_instance)


# Фикстуры данных (Пользователи)

@pytest.fixture
def registered_user(api_client):
    # Создает нового пользователя через API перед тестом и удаляет его после завершения теста
    # Возвращает словарь с данными пользователя и токенами
    
    user_data = Utils.generate_test_user()
    
    with allure.step(f"Регистрация нового пользователя через API: {user_data['email']}"):
        response = api_client.register(
            email=user_data['email'],
            password=user_data['password'],
            name=user_data['name']
        )
    
    yield response
    
   
@pytest.fixture
def ui_logged_in_user(driver, registered_user):
    # Берет данные из registered_user и выполняет вход через UI
    # Гарантирует, что в браузере есть активная сессия
    # В конце теста выполняет Logout через UI.
    
    user = registered_user['user']
    
    with allure.step("Авторизация пользователя через UI (подготовка сессии браузера)"):
        # Открываем главную, чтобы инициализировать страницу
        main_page = MainPage(driver)
        main_page.open()
        
        # Авторизация через методы Page Object
        from pages.auth_page import AuthPage
        auth = AuthPage(driver)
        if "/login" not in driver.current_url:
            driver.get(URLs.LOGIN)
        auth.login(user['email'], user['password'])
        main_page.wait.until(lambda d: "/" in d.current_url and "/login" not in d.current_url)
        
    yield user
    

# Фикстуры Page Objects


@pytest.fixture
def auth_page(driver):
    # Инициализирует страницу авторизации и открывает её    
    page = AuthPage(driver)
    page.open() 
    return page


@pytest.fixture
def main_page(driver):
    # Инициализирует главную страницу (Конструктор)
    # НЕ открывает её автоматически, чтобы тест мог контролировать момент открытия
    return MainPage(driver)


@pytest.fixture
def feed_page(driver):
    # Инициализирует страницу Ленты заказов
    return FeedPage(driver)


@pytest.fixture
def personal_account(driver):
    # Инициализирует страницу Личного кабинета
    return PersonalAccountPage(driver)


@pytest.fixture
def ingredients(api_client):
    # Получает список ингредиентов через API один раз за сессию/тест
    # Удобно использовать для параметризации или выбора случайных ингредиентов
    return api_client.get_ingredients()