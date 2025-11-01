from selenium.webdriver.common.by import By


class LocatorMaker:

    def metro(station):
        return [By.XPATH, f'//div[@class="select-search__select"]/descendant::*[text()="{station}"]']

    def time(option):
        return [By.XPATH, f'//div[@class="Dropdown-menu"]/descendant::*[text()="{option}"]']