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

    def testMultiplesElementos(self):
        elementos_name = self.driver.find_elements(By.NAME, "ultimo")
        self.assertGreater(len(elementos_name), 0, "No se encontraron elementos by NAME")

        elementos_class = self.driver.find_elements(By.CLASS_NAME, "rojo")
        self.assertGreater(
            len(elementos_class), 0, "No se encontraron elementos by CLASS NAME"
        )

        elementos_css = self.driver.find_elements(By.CSS_SELECTOR, "#noImportante")
        self.assertGreater(
            len(elementos_css), 0, "No se encontraron elementos by CSS SELECTOR"
        )

        elementos_id = self.driver.find_elements(By.ID, "noImportante")
        self.assertGreater(len(elementos_id), 0, "No se encontraron elementos by ID")

        elementos_link = self.driver.find_elements(By.LINK_TEXT, "Pagina 2")
        self.assertGreater(
            len(elementos_link), 0, "No se encontraron elementos by LINK TEXT"
        )

        elementos_link_parcial = self.driver.find_elements(
            By.PARTIAL_LINK_TEXT, "Pagina"
        )
        self.assertGreater(
            len(elementos_link_parcial),
            0,
            "No se encontraron elementos by PARTIAL LINK TEXT",
        )

        elementos_tag = self.driver.find_elements(By.TAG_NAME, "td")
        self.assertGreater(
            len(elementos_tag), 0, "No se encontraron elementos by TAG NAME"
        )

        elementos_xpath = self.driver.find_elements(By.XPATH, "//tr")
        self.assertGreater(
            len(elementos_xpath), 0, "No se encontraron elementos by XPATH"
        )

    def testCeldasYFilas(self):
        celdas = self.driver.find_elements(By.TAG_NAME, "td")
        self.assertGreater(len(celdas), 0, "No se encontraron celdas")
        for celda in celdas:
            print(celda.text)

        filas = self.driver.find_elements(By.XPATH, "//tr")
        self.assertGreater(len(filas), 0, "No se encontraron filas")
        print(len(filas))


if __name__ == "__main__":
    unittest.main()
