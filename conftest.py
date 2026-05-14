import pytest
import allure
from utils.driver_factory import DriverFactory
from utils.api_helpers import ApiHelper
from utils.helpers import Utils, UIAuthHelper
from pages.main_page import MainPage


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
        
        with allure.step(f"🛑 Закрытие браузера: {browser_name}"):
            DriverFactory.quit_driver(driver_instance)


# Фикстуры данных (Пользователи)

@pytest.fixture
def registered_user(api_client):
    # Создает нового пользователя через API перед тестом и удаляет его после завершения теста
    # Возвращает словарь с данными пользователя и токенами
    
    user_data = Utils.generate_test_user()
    
    with allure.step(f"📝 Регистрация нового пользователя через API: {user_data['email']}"):
        response = api_client.register(
            email=user_data['email'],
            password=user_data['password'],
            name=user_data['name']
        )
    
    yield response
    
    # Teardown: Удаление пользователя
    with allure.step("🗑️ Удаление тестового пользователя через API"):
        try:
            # Восстанавливаем токены для запроса на удаление
            api_client.access_token = response['accessToken']
            api_client.refresh_token = response['refreshToken']
            api_client.delete_user()
        except Exception as e:
            print(f"Не удалось удалить пользователя: {e}")


@pytest.fixture
def ui_logged_in_user(driver, registered_user):
    # Берет данные из registered_user и выполняет вход через UI
    # Гарантирует, что в браузере есть активная сессия
    # В конце теста выполняет Logout через UI.
    
    user = registered_user['user']
    
    with allure.step("🔐 Авторизация пользователя через UI (подготовка сессии браузера)"):
        # Открываем главную, чтобы инициализировать страницу
        main_page = MainPage(driver)
        main_page.open()
        
        # Используем хелпер для входа. Он сам проверит URL и выполнит логин.
        UIAuthHelper.login_via_ui(driver, user['email'], user['password'])
        
    yield user
    
    # Teardown: Выход из аккаунта через UI, чтобы очистить куки браузера
    with allure.step("🚪 Выход из аккаунта через UI (очистка сессии)"):
        try:
            UIAuthHelper.logout_via_ui(driver)
        except Exception as e:
            print(f"Не удалось выполнить logout: {e}")


# Фикстуры Page Objects


@pytest.fixture
def auth_page(driver):
    # Инициализирует страницу авторизации и открывает её
    
    from pages.auth_page import AuthPage
    page = AuthPage(driver)
    page.open("/login") # <-- ИСПРАВЛЕНО: передаем URL
    return page


@pytest.fixture
def main_page(driver):
    # Инициализирует главную страницу (Конструктор)
    # НЕ открывает её автоматически, чтобы тест мог контролировать момент открытия
    
    from pages.main_page import MainPage
    return MainPage(driver)


@pytest.fixture
def feed_page(driver):
    # Инициализирует страницу Ленты заказов
    
    from pages.feed_page import FeedPage
    return FeedPage(driver)


@pytest.fixture
def personal_account(driver):
    # Инициализирует страницу Личного кабинета
    
    from pages.personal_account import PersonalAccountPage
    return PersonalAccountPage(driver)


@pytest.fixture
def ingredients(api_client):
    # Получает список ингредиентов через API один раз за сессию/тест
    # Удобно использовать для параметризации или выбора случайных ингредиентов
    
    return api_client.get_ingredients()