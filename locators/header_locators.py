from selenium.webdriver.common.by import By

class HeaderLocators:
    CONSTRUCTOR_LINK = (By.CSS_SELECTOR, 'a[href="/"]')
    FEED_LINK = (By.CSS_SELECTOR, 'a[href="/feed"]')
    ACCOUNT_LINK = (By.CSS_SELECTOR, 'a[href="/account"]')