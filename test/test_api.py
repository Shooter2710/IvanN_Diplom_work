from kinopoisk_api import Kinopoisk_api
import pytest
import allure

api = Kinopoisk_api()


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Позитивное API-тестирование")
@allure.title("Поиск фильма по ID")
@allure.severity("Critical")
@pytest.mark.api
def test_id_search():
    with allure.step("Проверить соответствие названия найденного "
                     "фильма предполагаемому названию"):
        assert api.id_search(666) == api.expected_result("Форсаж")
    with allure.step("Проверить статус-код запроса"):
        assert api.response_id.status_code == 200


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Позитивное API-тестирование")
@allure.title("Поиск фильма по IMDbID")
@allure.severity("Critical")
@pytest.mark.api
def test_imdbId_search():
    with allure.step("Проверить соответствие названия найденного "
                     "фильма предполагаемому названию"):
        assert api.imdbId_search("tt0816692") ==\
               api.expected_result("Интерстеллар")
    with allure.step("Проверить статус-код запроса"):
        assert api.response_imdbId.status_code == 200


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Позитивное API-тестирование")
@allure.title("Поиск фильма по названию")
@allure.severity("Critical")
@pytest.mark.api
def test_name_search():
    with allure.step("Проверить соответствие названия найденного "
                     "фильма указанному названию"):
        assert api.name_search("Побег из Шоушенка")
    with allure.step("Проверить статус-код запроса"):
        assert api.response_name.status_code == 200


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Негативное API-тестирование")
@allure.title("Поиск фильма по несуществующему названию")
@allure.severity("Critical")
@pytest.mark.api
def test_neg_name_search():
    with allure.step("Проверить отсутствие результатов при поиске "
                     "по несуществующему названию"):
        assert api.neg_name_search("Иван Наряднов")
    with allure.step("Проверить статус-код запроса"):
        assert api.neg_response_name.status_code == 200


@allure.feature("Кинопоиск - интернет-сервис о кино")
@allure.story("Негативное API-тестирование")
@allure.title("Поиск фильма по несуществующему IMDbID")
@allure.severity("Critical")
@pytest.mark.api
def test_neg_imdbId_search():
    with allure.step("Проверить отсутствие результатов при поиске "
                     "по несуществующему IMDbID"):
        assert api.neg_imdbId_search("tt9999999")
    with allure.step("Проверить статус-код запроса"):
        assert api.neg_response_imdbId.status_code == 200
