from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv
import allure


class Kinopoisk_ui:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        with open("test_info.csv") as file:
            test_info = csv.DictReader(file)
            for var in test_info:
                self.url_ui = var["url_ui"]

    @allure.step("Открыть сайт https://www.kinopoisk.ru/")
    def open(self):
        """Функция открывает сайт"""
        self.driver.get(self.url_ui)

    @allure.step("Закрыть рекламу")
    def close_marketing(self):
        """Функция закрывает рекламу, появляющуюся при открытии сайта"""
        if self.wait.until(EC.visibility_of_element_located((
                By.CLASS_NAME, "ReactModal__Content"))):
            self.driver.find_element(
                    By.CLASS_NAME, "styles_root__mwAP6").click()

    @allure.step("Ввести в строку поиска название фильма: {name_movie}")
    def movie_search(self, name_movie: str):
        """Функция вводит в строку поиска указанное название фильма"""
        self.driver.find_element(
            By.CLASS_NAME, "kinopoisk-header-search-form-input__input"
            ).send_keys(name_movie)

    @allure.step("Нажать на кнопку поиска")
    def button_search(self):
        """Функция нажимает на кнопку поиска"""
        self.driver.find_element(
            By.CSS_SELECTOR, "[data-tid='f49ca51f']").click()

    @allure.step("Поиск предполагаемых значений в 'Скорее всего, вы ищете:'"
                 "(название фильма: {name_movie},"
                 "имя и фамилия режиссера фильма: {director_name_surname})")
    def search_result(self, name_movie: str, director_name_surname: str):
        """
        Функция ищет в разделе 'Скорее всего, вы ищете:' указанные
        предполагаемые 'название' фильма и 'имя фамилия' режиссера фильма.

        При положительном итоге возвращает True, при отрицательном False.
        """
        if self.wait.until(EC.text_to_be_present_in_element((
            By.CSS_SELECTOR, ".most_wanted"), name_movie))\
            and self.wait.until(EC.text_to_be_present_in_element((
                By.CSS_SELECTOR, ".most_wanted"), director_name_surname)):
            return True
        else:
            return False
