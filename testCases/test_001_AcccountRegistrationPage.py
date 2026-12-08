import os
import time

import pytest

from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistrationPage import AccountRegistrationPage
from utilities import randomString
from utilities.readProperties import ReadConfig
from utilities.customerLogger import LogGen


class Test_001_AccountReg:
    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen.loggen()  # for logging

    @pytest.mark.regression
    def test_account_reg(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.logger.info('launching application')
        self.driver.maximize_window()
        time.sleep(5)
        self.hp = HomePage(self.driver)
        self.logger.info('Click on My Account')
        self.hp.clickMyAccount()
        self.hp.clickRegister()

        self.logger.info('Providing customer details for registration')
        self.regpage = AccountRegistrationPage(self.driver)
        self.regpage.setFirstName("Jonny")
        self.regpage.setLastName("Walker")
        self.email = randomString.random_string_generator() + '@gmail.com'
        self.regpage.setEmail(self.email)
        self.regpage.setTelephone("65656562")
        self.regpage.setPassword("abcxyz")
        self.regpage.setConfirmPassword("abcxyz")
        self.regpage.setPrivacyPolicy()
        self.regpage.clickContinue()
        self.confmsg = self.regpage.getconfirmationmsg()

        print(f"\n\n========== CONFIRMATION MESSAGE CAPTURED: '{self.confmsg}' ==========\n\n")

        if self.confmsg == "Your Account Has Been Created!":
            self.driver.close()
            assert True
        else:
            self.driver.save_screenshot(os.path.abspath(os.curdir) + "\\screenshots" + "test_account_req.png")
            self.driver.close()
            assert False
        self.logger.info("***test_001_AccountRegistration ended***")
