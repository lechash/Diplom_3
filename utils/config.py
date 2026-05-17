# URLs вынесены в отдельный класс
class URLs:
    BASE_URL = "https://qa-stellarburgers.education-services.ru/"
    API_BASE_URL = f"{BASE_URL}/api"
    
    # Страницы
    LOGIN = f"{BASE_URL}login"
    REGISTER = f"{BASE_URL}register"
    FORGOT_PASSWORD = f"{BASE_URL}forgot-password"
    RESET_PASSWORD = f"{BASE_URL}reset-password"
    MAIN = f"{BASE_URL}"
    FEED = f"{BASE_URL}feed"
    ACCOUNT_PROFILE = f"{BASE_URL}account/profile"
    ACCOUNT_HISTORY = f"{BASE_URL}account/order-history"


# Тестовые данные вынесены в отдельный класс
class TestData:
    DEFAULT_USER = {
        "email": "testuser@stellar.com",
        "password": "qwerty123",
        "name": "Test User"
    }
    
    # Шаблоны для генерации
    EMAIL_DOMAIN = "stellar-test.com"
    PASSWORD_LENGTH = 12
    MIN_INGREDIENTS_FOR_ORDER = 3


# Настройки таймаутов и драйвера
class Settings:
    TIMEOUT = 10  # секунд для WebDriverWait
    IMPLICIT_WAIT = 5


#  Единый интерфейс для обратной совместимости
class Config:
    # Объединяет все конфигурационные классы для удобства импорта
    URLs = URLs
    TestData = TestData
    Settings = Settings
    
    # Алиасы для старого кода
    BASE_URL = URLs.BASE_URL
    API_BASE_URL = URLs.API_BASE_URL
    TIMEOUT = Settings.TIMEOUT
    IMPLICIT_WAIT = Settings.IMPLICIT_WAIT