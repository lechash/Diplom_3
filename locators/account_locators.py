from selenium.webdriver.common.by import By

class AccountLocators:
    PROFILE_LINK = (By.XPATH, "//nav//a[normalize-space()='Профиль']")    
    ORDER_HISTORY_LINK = (By.XPATH, "//nav//a[normalize-space()='История заказов']")    
    LOGOUT_BUTTON = (By.XPATH, "//nav//button[normalize-space()='Выход']")

    NAME_INPUT = (By.XPATH, "//label[normalize-space()='Имя']/following-sibling::input")    
    EMAIL_INPUT = (By.XPATH, "//label[normalize-space()='Email']/following-sibling::input")

    HISTORY_ORDER_ITEM = (By.CSS_SELECTOR, '.OrderHistory_link__1iNby')

    LOGIN_LINK = (By.CSS_SELECTOR, 'a[href="/login"]')
    REGISTER_LINK = (By.CSS_SELECTOR, 'a[href="/register"]')    
    FORGOT_PASSWORD_LINK = (By.CSS_SELECTOR, 'a[href="/forgot-password"]')


    RECOVERY_EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    RECOVERY_SUBMIT = (By.XPATH, "//button[text()='Восстановить']")
    PASSWORD_TOGGLE = (By.CSS_SELECTOR, ".input__icon")
    
  
    LOGIN_EMAIL_FIELD = (By.XPATH, "//input[@name='name' and @type='text']")
    LOGIN_PASSWORD_FIELD = (By.NAME, "Пароль")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
