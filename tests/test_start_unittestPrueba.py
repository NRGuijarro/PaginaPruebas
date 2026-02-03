import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By


class TestStartUnittestPrueba(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Edge()
        self.driver.implicitly_wait(10)
        self.driver.get("http://www.clouditeducation.com/pruebas")

    def tearDown(self):
        if self.driver:
            self.driver.quit()

    def testId(self):
        elemento = self.driver.find_element(By.ID, "noImportante")
        self.assertIsNotNone(elemento, "El elemento by ID no fue encontrado")

    def testName(self):
        elemento2 = self.driver.find_element(By.NAME, "ultimo")
        self.assertIsNotNone(elemento2, "El elemento by NAME no fue encontrado")


if __name__ == "__main__":
    unittest.main()
