from selenium.webdriver.common.by import By

class ModalLocators:
    MODAL_WINDOW = (By.CSS_SELECTOR, '.Modal_modal__P3_V5')    
    MODAL_OVERLAY = (By.CSS_SELECTOR, '.Modal_modal_overlay__x2ZCr')    
    CLOSE_BUTTON = (By.CSS_SELECTOR, 'section[class*="Modal_modal"] button[class*="close"]')

    INGREDIENT_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")    
    INGREDIENT_NAME = (By.XPATH, "//h2[text()='Детали ингредиента']/following-sibling::p")    

    # Заказ (успешное создание)
    ORDER_NUMBER = (By.CSS_SELECTOR, '.text_type_digits-large.mb-8') 
    SUCCESS_MESSAGE = (By.XPATH, "//p[text()='Ваш заказ начали готовить']")