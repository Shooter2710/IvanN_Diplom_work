import pytest
from selenium import webdriver
from kinopoisk_ui import Kinopoisk_ui as ui
import allure


@pytest.fixture(scope="session")
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(3)
    driver.maximize_window()
    ui(driver).open()
    yield driver
    driver.quit()


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Функциональное UI-тестирование")
@allure.title("Поиск фильма по названию на кириллице")
@allure.severity("Critical")
@pytest.mark.ui
def test_ui1(driver):
    ui(driver).movie_search("Начало")
    ui(driver).button_search()
    with allure.step("Проверить соответствие результата поиска указанным "
                     "названию и режиссеру фильма"):
        assert ui(driver).search_result("Начало", "Кристофер Нолан")


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Функциональное UI-тестирование")
@allure.title("Поиск фильма по названию на латинице")
@allure.severity("Critical")
@pytest.mark.ui
def test_ui2(driver):
    ui(driver).movie_search("Inception")
    ui(driver).button_search()
    with allure.step("Проверить соответствие результата поиска указанным "
                     "названию и режиссеру фильма"):
        assert ui(driver).search_result("Начало", "Кристофер Нолан")


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Функциональное UI-тестирование")
@allure.title("Поиск фильма по иностранному названию на кириллице")
@allure.severity("Critical")
@pytest.mark.ui
def test_ui3(driver):
    ui(driver).movie_search("Инсепшен")
    ui(driver).button_search()
    with allure.step("Проверить соответствие результата поиска указанным "
                     "названию и режиссеру фильма"):
        assert ui(driver).search_result("Начало", "Кристофер Нолан")


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Функциональное UI-тестирование")
@allure.title("Поиск фильма по названию в нижнем регистре")
@allure.severity("Critical")
@pytest.mark.ui
def test_ui4(driver):
    ui(driver).movie_search("начало")
    ui(driver).button_search()
    with allure.step("Проверить соответствие результата поиска указанным "
                     "названию и режиссеру фильма"):
        assert ui(driver).search_result("Начало", "Кристофер Нолан")


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Функциональное UI-тестирование")
@allure.title("Поиск фильма по названию в верхнем регистре")
@allure.severity("Critical")
@pytest.mark.ui
def test_ui5(driver):
    ui(driver).movie_search("НАЧАЛО")
    ui(driver).button_search()
    with allure.step("Проверить соответствие результата поиска указанным "
                     "названию и режиссеру фильма"):
        assert ui(driver).search_result("Начало", "Кристофер Нолан")
