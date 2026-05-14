from selenium.webdriver.common.by import By

class MainPageLocators:
    TAB_BUNS = (By.XPATH, "//span[text()='Булки']")
    TAB_SAUCES = (By.XPATH, "//span[text()='Соусы']")
    TAB_FILLINGS = (By.XPATH, "//span[text()='Начинки']")

    INGREDIENT_CARD = (By.CSS_SELECTOR, '.BurgerIngredient_ingredient__1TVf6')
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, '.counter_counter__num__3nue1')

    # Зоны для Drag-and-Drop
    DROP_ZONE_TOP = (By.CSS_SELECTOR, '.constructor-element_pos_top')  # Верхняя булка
    DROP_ZONE_BOTTOM = (By.CSS_SELECTOR, '.constructor-element_pos_bottom')  # Нижняя булка
    DROP_ZONE_INGREDIENTS = (By.CSS_SELECTOR, '.BurgerConstructor_basket__listContainer__3P_AM')  # Основная зона для начинок
    
    BASKET_ITEMS = (By.CSS_SELECTOR, '.BasketItem_basketItem__listItem__3yMU_')
    TOTAL_PRICE = (By.CSS_SELECTOR, '.BurgerConstructor_basket__totalContainer__2Z-ho .text_type_digits-medium')

    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")