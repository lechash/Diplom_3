import tempfile
import shutil
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from typing import Union

class DriverFactory:
    @staticmethod
    def create_chrome_driver() -> webdriver.Chrome:
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--incognito")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--ignore-certificate-errors")
        
        # Временная директория для профиля
        temp_dir = tempfile.mkdtemp(prefix="chrome_")
        chrome_options.add_argument(f"--user-data-dir={temp_dir}")
        
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        })
        return driver

    @staticmethod
    def create_firefox_driver() -> webdriver.Firefox:
        firefox_options = webdriver.FirefoxOptions()
        firefox_options.add_argument("-private")
        firefox_options.add_argument("--width=1920")
        firefox_options.add_argument("--height=1080")
        firefox_options.add_argument("--disable-notifications")
        
        geckodriver_path = shutil.which("geckodriver")
        if geckodriver_path:
            service = FirefoxService(executable_path=geckodriver_path)
        else:
            service = FirefoxService(GeckoDriverManager().install())
        
        return webdriver.Firefox(service=service, options=firefox_options)

    @staticmethod
    def get_driver(browser_name: str) -> Union[webdriver.Chrome, webdriver.Firefox]:
        drivers = {
            "chrome": DriverFactory.create_chrome_driver,
            "firefox": DriverFactory.create_firefox_driver
        }
        driver_creator = drivers.get(browser_name.lower())
        if not driver_creator:
            raise ValueError(f"Браузер '{browser_name}' не поддерживается.")
        return driver_creator()

    @staticmethod
    def quit_driver(driver):
        if driver:
            try:
                driver.quit()
            except Exception as e:
                print(f"Ошибка при закрытии драйвера: {str(e)}")