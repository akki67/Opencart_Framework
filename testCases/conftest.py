
import os
import pytest
from selenium import webdriver
from datetime import datetime

# from webdriver_manager.chrome import ChromeDriverManager
# from webdriver_manager.firefox import GeckoDriverManager
# from webdriver_manager.microsoft import EdgeChromiumDriverManager

@pytest.fixture()
def setup(browser):
    if browser == 'chrome':
        driver = webdriver.Chrome()
        print('Launching the Chrome browser')
    elif browser == 'firefox':
        driver = webdriver.Firefox()
        print('Launching the Firefox browser')
    elif browser == 'edge':
        driver = webdriver.Edge()
        print('Launching the Edge browser')
    else:
        driver = webdriver.Chrome()
        print('Please pass the right browser...')

    return driver


def pytest_addoption(parser):  # Fixed typo
    parser.addoption("--browser", default="chrome")  # Added default


@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")


# It is hook for Adding Environment info to HTML Report
def pytest_configure(config):
    config.metadata['Project Name'] = 'Opencart_Framework'
    config.metadata['Module Name'] = 'CustRegistration'
    config.metadata['Tester'] = 'AkkiKingPython'


# It is Hook for delete/modify Environment info to HTML Report
@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)
    metadata.pop('Plugins', None)


# Specifying report folder location and save report with timestamp
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    config.option.htmlpath = os.path.abspath(os.curdir) + '\\reports\\' + datetime.now().strftime(
        "%d-%m-%Y %H-%M-%S") + ".html"
