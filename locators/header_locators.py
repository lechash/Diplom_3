from selenium.webdriver.common.by import By

class HeaderLocators:
    FEED_LINK = (By.CSS_SELECTOR, 'a[href="/feed"]')
    ACCOUNT_LINK = (By.CSS_SELECTOR, 'a[href="/account"]')