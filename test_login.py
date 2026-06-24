from selenium import webdriver
driver = webdriver.Chrome()
driver.get('https:demowebshop.tricentis.com/')
driver.maximize_window()

class Test_Register:
    def test_register(self):
        driver.find_element('xpath',"//a[text()='Register']").click()
    def test_gender(self):
        driver.find_element('id','gender-male').click()
    def test_first_name(self):
        driver.find_element('id','FirstName').send_keys('Manoj Kiran')
    def test_last_name(self):
        driver.find_element('id', 'LastName').send_keys('K M')
    def test_enter_email(self):
        driver.find_element('id','Email').send_keys('manojkirankm@gmail.com')
    def test_enter_password(self):
        driver.find_element('id','Password').send_keys('manoj123$')
    def test_enter_confirm_password(self):
        driver.find_element('id','ConfirmPassword').send_keys('manoj123$')
    def test_register_button(self):
        driver.find_element('id','register-button').click()


class Test_Login:
    def test_login_link(self):
        driver.find_element('xpath',"//a[text()='Log in']").click()
    def test_enter_email(self):
        driver.find_element('id','Email').send_keys('manojkirankm@gmail.com')
    def test_enter_password(self):
        driver.find_element('id','Password').send_keys('manoj123$')
    def test_remember_me(self):
        driver.find_element('id','RememberMe').click()
    def test_login_button(self):
        driver.find_element('xpath','//input[@value="Log in"]').click()




