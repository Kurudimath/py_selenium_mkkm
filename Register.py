from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver = webdriver.Chrome(options=opts)
driver.maximize_window()
WebDriverWait(driver,10)
driver.get('https://testautomationpractice.blogspot.com/')
# driver.find_element('id','name').send_keys('Manoj Kiran K M')
# driver.find_element('id','email').send_keys('manojkirankm@gmail.com')
# driver.find_element('id','phone').send_keys('8277747768')
# driver.find_element('id','textarea').send_keys('Hormavu, Kalkere, Bengaluru -560043')
# driver.find_element('id','male').click()
# driver.find_element('id','sunday').click()
# drop = driver.find_element('id','country')
# sel_obj = Select(drop)
# sel_obj.select_by_value('india')
#
# drop1 = driver.find_element('id','colors')
# sel_obj1 = Select(drop1)
# sel_obj1.select_by_visible_text('Blue')
#



##########################################
#
# class Register:
#     def name_input(self):
#         driver.find_element('id','name').send_keys('Manoj Kiran K M')
#
#     def email_input(self):
#         driver.find_element('id','email').send_keys('manojkirankm@gmail.com')
#
#     def phoneNo_input(self):
#         driver.find_element('id','phone').send_keys('8277747768')
#
#     def address_input(self):
#         driver.find_element('id','textarea').send_keys('Hormavu, Kalkere, Bengaluru -560043')
#
#     def gender_btn(self):
#         driver.find_element('id','male').click()
#
#     def checkbox_click(self):
#         driver.find_element('id','sunday').click()
#
#     def country_select(self):
#         drop = driver.find_element('id','country')
#         sel_obj = Select(drop)
#         sel_obj.select_by_value('india')
#
#     def colour_select(self):
#         drop1 = driver.find_element('id','colors')
#         sel_obj1 = Select(drop1)
#         sel_obj1.select_by_visible_text('Blue')
#
#
#     def animal_select(self):
#         drop2 = driver.find_element('id','animals')
#         sel_obj2 = Select(drop2)
#         sel_obj2.select_by_index(3)
#
#
# register_ = Register()
# register_.name_input()
# register_.email_input()
# register_.phoneNo_input()
# register_.address_input()
# register_.gender_btn()
# register_.checkbox_click()
# register_.country_select()
# register_.colour_select()
# register_.animal_select()


#####################################################

# class Register():
#     name = ('id','name')
#     mail = ('id','email')
#     phoneno = ('id','phone')
#     address = ('id','textarea')
#     gender = ('id','male')
#     checkbox = ('id','sunday')
#     country = ('id','country')
#     colour = ('id','colors')
#     animal = ('id','animals')
#
#     def name_input(self):
#         ele = driver.find_element(*self.name)
#         ele.clear()
#         ele.send_keys('Manoj Kiran K M')
#
#     def email_input(self):
#         ele1 = driver.find_element(*self.mail)
#         ele1.clear()
#         ele1.send_keys('manojkirankm@gmailcom')
#
#     def phoneNo_input(self):
#         ele2 = driver.find_element(*self.phoneno)
#         ele2.clear()
#         ele2.send_keys('8277747768')
#
#     def  address_input(self):
#         ele3 = driver.find_element(*self.address)
#         ele3.clear()
#         ele3.send_keys('Hormavu, Kalkere, Bengaluru -560043')
#
#     def gender_btn(self):
#         driver.find_element(*self.gender).click()
#
#     def checkbox_click(self):
#         driver.find_element(*self.checkbox).click()
#
#     def country_select(self):
#         drop = driver.find_element(*self.country)
#         sel_obj = Select(drop)
#         sel_obj.select_by_value('india')
#
#     def colour_select(self):
#         drop1 = driver.find_element(*self.colour)
#         sel_obj1 = Select(drop1)
#         sel_obj1.select_by_visible_text('Blue')
#
#     def animal_select(self):
#         drop2 = driver.find_element(*self.animal)
#         sel_obj2 = Select(drop2)
#         sel_obj2.select_by_index(3)
#
#
#
#
# register_ = Register()
# register_.name_input()
# register_.email_input()
# register_.phoneNo_input()
# register_.address_input()
# register_.gender_btn()
# register_.checkbox_click()
# register_.country_select()
# register_.colour_select()
# register_.animal_select()

########################################

from test.base_page import Basepage
from time import sleep
driver.implicitly_wait(10)
class Register(Basepage):
    name = ('id', 'name')
    mail = ('id','email')
    phoneno = ('id','phone')
    address = ('id','textarea')
    gender = ('id','male')
    checkbox = ('id','sunday')
    country = ('id','country')
    colour = ('id','colors')
    animal = ('id','animals')

    def name_input(self):
        self.send_keys(self.name,'Manoj Kiran K M')

    def mail_input(self):
        self.send_keys(self.mail,'manojkirankm@gmail.com')

    def phoneNo_input(self):
        self.send_keys(self.phoneno,8277747768)

    def address_input(self):
        self.send_keys(self.address,'Hormavu, Kalkere, Bengaluru -560043')

    def gender_btn(self):
        self.click_method(self.gender)

    def checkbox_click(self):
        self.click_method(self.checkbox)
    sleep(2)
    def country_select(self):
        self.select_method(self.country,'japan')
    sleep(2)
    def colour_select(self):
        self.select_method(self.colour,'blue')
    sleep(2)
    def animal_select(self):
        self.select_method(self.animal,'dog')


register_ = Register(driver)
register_.name_input()
register_.mail_input()
register_.phoneNo_input()
register_.address_input()
register_.gender_btn()
register_.country_select()
register_.checkbox_click()
register_.colour_select()
register_.animal_select()