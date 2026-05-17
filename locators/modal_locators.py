from selenium.webdriver.common.by import By

class ModalLocators:
    MODAL_OVERLAY = (By.CSS_SELECTOR, '.Modal_modal_overlay__x2ZCr')    
    CLOSE_BUTTON = (By.CSS_SELECTOR, 'section[class*="Modal_modal"] button[class*="close"]')
    INGREDIENT_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")    
    ORDER_NUMBER = (By.CSS_SELECTOR, '.text_type_digits-large.mb-8') 