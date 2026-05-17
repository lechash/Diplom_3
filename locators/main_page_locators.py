from selenium.webdriver.common.by import By

class MainPageLocators:
    INGREDIENT_CARD = (By.CSS_SELECTOR, '.BurgerIngredient_ingredient__1TVf6')
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, '.counter_counter__num__3nue1')
    DROP_ZONE_INGREDIENTS = (By.CSS_SELECTOR, '.BurgerConstructor_basket__listContainer__3P_AM')
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")