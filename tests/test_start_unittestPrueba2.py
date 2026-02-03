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

    def testClase(self):
        elemento = self.driver.find_element(By.CLASS_NAME, "rojo")
        self.assertIsNotNone(elemento, "El elemento by CLASS NAME no fue encontrado")

    def testLinkYLinkParcial(self):
        elemento_link = self.driver.find_element(By.LINK_TEXT, "Pagina 2")
        self.assertIsNotNone(elemento_link, "El elemento by LINK TEXT no fue encontrado")

        elemento_link_parcial = self.driver.find_element(By.PARTIAL_LINK_TEXT, "Pagina")
        self.assertIsNotNone(
            elemento_link_parcial,
            "El elemento by PARTIAL LINK TEXT no fue encontrado",
        )


if __name__ == "__main__":
    unittest.main()
