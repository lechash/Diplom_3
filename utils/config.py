class Config:
    BASE_URL = "https://qa-stellarburgers.education-services.ru/"
    API_BASE_URL = f"{BASE_URL}/api"
    
    TIMEOUT = 10  # секунд
    IMPLICIT_WAIT = 5

    # Тестовые данные (шаблон)
    TEST_USER = {
        "email": "testuser@stellar.com",
        "password": "qwerty123",
        "name": "Test User"
    }

    @classmethod
    def get_base_url(cls):
        return cls.BASE_URL

    @classmethod
    def get_timeout(cls):
        return cls.TIMEOUT