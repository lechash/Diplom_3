from selenium.webdriver.common.by import By

class FeedPageLocators:
    FEED_TITLE = (By.XPATH, "//h1[normalize-space()='Лента заказов']")
    
    TOTAL_ORDERS = (By.XPATH, "//p[normalize-space()='Выполнено за все время:']/following-sibling::p[1]")
    TODAY_ORDERS = (By.XPATH, "//p[normalize-space()='Выполнено за сегодня:']/following-sibling::p[1]")

    IN_PROGRESS_ORDERS_LIST = (By.CSS_SELECTOR, '.OrderFeed_orderList__cBvyi')
    
    ORDER_CARD = (By.CSS_SELECTOR, '.OrderHistory_link__1iNby')
    ORDER_NUMBER = (By.CSS_SELECTOR, '.text_type_digits-default')