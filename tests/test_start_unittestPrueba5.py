import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class TestStartUnittestPrueba(unittest.TestCase):
    def setUp(self):
        options = webdriver.EdgeOptions()
        options.add_experimental_option("detach", True)
        self.driver = webdriver.Edge(options=options)
        self.driver.implicitly_wait(10)
        self.driver.get("http://www.clouditeducation.com/pruebas")
        time.sleep(10)

    def tearDown(self):
        if self.driver:
            self.driver.quit()

    def testClickEnPagina(self):
        wait = WebDriverWait(self.driver, 10)
        elemento_click = wait.until(
            EC.element_to_be_clickable((By.ID, "noImportante"))
        )
        elemento_click.click()
        print("Click realizado en el elemento")

    def testEscribirEnCuadroTexto(self):
        wait = WebDriverWait(self.driver, 15)
        cuadro_texto = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input"))
        )
        cuadro_texto.send_keys("nelson")
        print("Texto 'nelson' escrito en el cuadro de texto")


if __name__ == "__main__":
    unittest.main()
