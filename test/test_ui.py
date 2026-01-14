import pytest
from selenium import webdriver
from kinopoisk_ui import Kinopoisk_ui
import allure


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(3)
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.title("Тестирование UI")
@allure.description("1. Поиск фильма по названию на кириллице; "
                    "2. Поиск фильма по названию на латинице; "
                    "3. Поиск фильма по иностранному названию на кириллице; "
                    "4. Поиск фильма по названию в нижнем регистре; "
                    "5. Поиск фильма по названию в верхнем регистре.")
@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.severity("Critical")
@pytest.mark.ui
def test_ui(driver):
    kino_ui = Kinopoisk_ui(driver)
    kino_ui.open()
    kino_ui.close_marketing()

    kino_ui.movie_search("Начало")
    kino_ui.button_search()
    with allure.step("Проверить соответствие результата поиска указанным"
                     "'название' фильма и 'имя фамилия' режиссера фильма"):
        assert kino_ui.search_result("Начало", "Кристофер Нолан")

    kino_ui.movie_search("Inception")
    kino_ui.button_search()
    with allure.step("Проверить соответствие результата поиска указанным"
                     "'название' фильма и 'имя фамилия' режиссера фильма"):
        assert kino_ui.search_result("Начало", "Кристофер Нолан")

    kino_ui.movie_search("Инсепшен")
    kino_ui.button_search()
    with allure.step("Проверить соответствие результата поиска указанным"
                     "'название' фильма и 'имя фамилия' режиссера фильма"):
        assert kino_ui.search_result("Начало", "Кристофер Нолан")

    kino_ui.movie_search("начало")
    kino_ui.button_search()
    with allure.step("Проверить соответствие результата поиска указанным"
                     "'название' фильма и 'имя фамилия' режиссера фильма"):
        assert kino_ui.search_result("Начало", "Кристофер Нолан")

    kino_ui.movie_search("НАЧАЛО")
    kino_ui.button_search()
    with allure.step("Проверить соответствие результата поиска указанным"
                     "'название' фильма и 'имя фамилия' режиссера фильма"):
        assert kino_ui.search_result("Начало", "Кристофер Нолан")
