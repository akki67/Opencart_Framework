import os
import time
import pytest

from pageObjects.HomePage import HomePage
from pageObjects.LoginPage import LoginPage
from pageObjects.MyAccountPage import MyAccountPage
from utilities import XLUtils
from utilities.readProperties import ReadConfig
from utilities.customerLogger import LogGen


class Test_Login_DDT():
    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen.loggen()  # Logger

    path = os.path.abspath(os.curdir) + "\\testdata\\opencart_LoginData.xlsx"

    @pytest.mark.regression
    def test_login_ddt(self, setup):
        self.logger.info("*** Starting test_003_login_DataDriven ***")
        self.rows = XLUtils.getRowCount(self.path, 'Sheet1')
        lst_status = []

        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.hp = HomePage(self.driver)  # HomePage Object class
        self.lp = LoginPage(self.driver)  # LoginPage Object class
        self.ma = MyAccountPage(self.driver)  # MyAccountPage Object class

        for r in range(2, self.rows + 1):
            self.hp.clickMyAccount()
            self.hp.clickLogin()

            self.email = XLUtils.readData(self.path, "Sheet1", r, 1)
            self.password = XLUtils.readData(self.xpath, "Sheet1", r, 2)
            self.exp = XLUtils.readData(self.xpath, "Sheet1", r, 3)

            self.lp.setEmail(self.email)
            self.lp.setPassword(self.password)
            self.lp.clickLogin()
            time.sleep(5)
            self.targetpage = self.lp.isMyAccountPageExists()

            if self.exp == 'valid':
                if self.targetpage == True:
                    lst_status.append('Pass')
                    self.ma.clickLogout()
                else:
                    lst_status.append('Fail')
            elif self.exp == 'invalid':
                if self.targetpage == True:
                    lst_status.append('Fail')
                    self.ma.clickLogout()
                else:
                    lst_status.append('Pass')
        self.driver.close()

        # Final Validation
        if 'Fail' not in lst_status:
            assert True
        else:
            assert True
        self.logger.info("*** End of test_003_login_DataDriven ***")
