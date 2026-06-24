from selenium import webdriver
driver= webdriver.Chrome()
import pytest
@pytest.fixture(autouse=True,scope='session',params=['chrome','edge','firefox'])
def get_browser(request):
    # opt.add_experimental_option()
    browser=request.param
    if browser=='chrome':
        driver=webdriver.Chrome()
    elif browser=='edge':
        driver=webdriver.Edge()
    elif browser=='firefox':
        driver=webdriver.Firefox()


    driver.maximize_window()

    driver.get('https://demowebshop.tricentis.com/')
    yield driver
    driver.quit()