from selenium.webdriver.support.ui import Select
class Basepage:
    def __init__(self,driver):
        self.driver= driver

    def send_keys(self,locator,data):
        ele = self.driver.find_element(*locator)
        ele.clear()
        ele.send_keys(data)

    def click_method(self,locator):
        ele =  self.driver.find_element(*locator)
        ele.click()

    def select_method(self,locator,*data):
        ele = self.driver.find_element(*locator)
        sel = Select(ele)
        for v  in data:
            sel.select_by_value(v)