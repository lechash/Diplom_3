import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.header_locators import HeaderLocators
from locators.modal_locators import ModalLocators
from pages.modals.ingredient_modal import IngredientModal
from pages.modals.order_details_modal import OrderDetailsModal
from pages.auth_page import AuthPage
from pages.personal_account import PersonalAccountPage
from pages.feed_page import FeedPage

class MainPage(BasePage):
    DRAG_AND_DROP_JS = """
    function simulateDragDrop(sourceNode, destinationNode) {
        var EVENT_TYPES = { DRAG_END: 'dragend', DRAG_START: 'dragstart', DROP: 'drop' }
        function createCustomEvent(type) {
            var event = new CustomEvent("CustomEvent")
            event.initCustomEvent(type, true, true, null)
            event.dataTransfer = { data: {}, setData: function(type, val) { this.data[type] = val }, getData: function(type) { return this.data[type] } }
            return event
        }
        function dispatchEvent(node, type, event) {
            if (node.dispatchEvent) return node.dispatchEvent(event)
            if (node.fireEvent) return node.fireEvent("on" + type, event)
        }
        var event = createCustomEvent(EVENT_TYPES.DRAG_START)
        dispatchEvent(sourceNode, EVENT_TYPES.DRAG_START, event)
        var dropEvent = createCustomEvent(EVENT_TYPES.DROP)
        dropEvent.dataTransfer = event.dataTransfer
        dispatchEvent(destinationNode, EVENT_TYPES.DROP, dropEvent)
        var dragEndEvent = createCustomEvent(EVENT_TYPES.DRAG_END)
        dragEndEvent.dataTransfer = event.dataTransfer
        dispatchEvent(sourceNode, EVENT_TYPES.DRAG_END, dragEndEvent)
    }
    simulateDragDrop(arguments[0], arguments[1]);
    """

    def __init__(self, driver):
        super().__init__(driver)
        self.ingredient_modal = IngredientModal(driver)
        self.order_modal = OrderDetailsModal(driver)

    def open(self) -> 'MainPage':
        super().open("/")
        # Ждем загрузки ингредиентов, чтобы убедиться, что страница готова
        self.wait_for_element_visible(MainPageLocators.INGREDIENT_CARD, timeout=15)
        return self

    @allure.step("Переход в ленту заказов")
    def go_to_feed(self) -> FeedPage:
        self.click(HeaderLocators.FEED_LINK)
        return FeedPage(self.driver)
    
    @allure.step("Переход в личный кабинет")
    def go_to_account(self):
        self.click(HeaderLocators.ACCOUNT_LINK)
        self.wait.until(lambda d: "/login" in d.current_url or "/account" in d.current_url)
        if "/login" in self.get_current_url():
            return AuthPage(self.driver)
        else:
            return PersonalAccountPage(self.driver)

        
    @allure.step("Нажатие кнопки 'Войти в аккаунт' (если не авторизован)")
    def click_login_button_header(self) -> AuthPage:
        self.click(MainPageLocators.LOGIN_BUTTON_HEADER)
        return AuthPage(self.driver)

    @allure.step("Поиск ингредиента по названию: {name}")
    def get_ingredient_by_name(self, name: str):
        self.wait_for_element_visible(MainPageLocators.INGREDIENT_CARD, timeout=15)
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_CARD)
        for ing in ingredients:
            if name.lower() in ing.text.lower():
                return ing
        return None
    
    @allure.step("Получение значения счетчика ингредиента")
    def get_ingredient_counter_value(self, ingredient_element) -> int:
        try:
            counter_el = ingredient_element.find_element(*MainPageLocators.INGREDIENT_COUNTER)
            text = counter_el.text.strip()
            return int(text) if text.isdigit() else 0
        except:
            return 0
    
    @allure.step("Клик по ингредиенту - открытие модалки")
    def click_ingredient(self, ingredient_element) -> IngredientModal:
        self.driver.execute_script("arguments[0].click();", ingredient_element)
        self.wait_for_element_visible(ModalLocators.INGREDIENT_TITLE)
        return self.ingredient_modal

    @allure.step("Перетаскивание ингредиента в конструктор")
    def drag_ingredient_to_constructor(self, ingredient_element, drop_zone_locator=None):
        if not drop_zone_locator:
            drop_zone_locator = MainPageLocators.DROP_ZONE_INGREDIENTS
        
        source = ingredient_element
        target = self.find_element(drop_zone_locator)
        
        # Выполняем JS DnD
        self.driver.execute_script(self.DRAG_AND_DROP_JS, source, target)
        
        # Ждем обновления счетчика
        self.wait.until(
            lambda d: self.get_ingredient_counter_value(ingredient_element) > 0
        )

    @allure.step("Нажатие кнопки 'Оформить заказ'")
    def click_order_button(self) -> OrderDetailsModal:
        self.click(MainPageLocators.ORDER_BUTTON)
        self.wait_for_element_visible(ModalLocators.ORDER_NUMBER)
        return self.order_modal
    
    @allure.step("Проверка: ингредиенты загружены")
    def are_ingredients_loaded(self) -> bool:
        return self.is_element_present(MainPageLocators.INGREDIENT_CARD)           