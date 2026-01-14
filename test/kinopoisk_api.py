import requests
import json
import csv
import allure


class Kinopoisk_api:
    def __init__(self):
        with open("test_info.csv") as file:
            test_info = csv.DictReader(file)
            for var in test_info:
                self.base_url = var["base_url_api"]
                self.token = var["token"]

    @allure.step("Поиск фильма по ID: {id_movie}")
    def id_search(self, id_movie: int) -> str:
        """
        Функция ищет фильм по указанному ID.

        Возвращает название найденного фильма.
        """
        headers = {
            "X-API-KEY": self.token,
            "Content-Type": "application/json"
        }
        self.response_id = requests.get(self.base_url + "api/v2.2/"
                                        f"films/{id_movie}",
                                        headers=headers)
        res = json.loads(self.response_id.text)
        return (res["nameRu"])

    @allure.step("Поиск фильма по IMDbID: {imdbId_movie}")
    def imdbId_search(self, imdbId_movie: str) -> str:
        """
        Функция ищет фильм по указанному IMDbID.

        Возвращает название найденного фильма.
        """
        headers = {
            "X-API-KEY": self.token,
            "Content-Type": "application/json"
        }
        self.response_imdbId = requests.get(self.base_url + "api/v2.2/"
                                            f"films?imdbId={imdbId_movie}",
                                            headers=headers)
        res = json.loads(self.response_imdbId.text)
        return (res["items"][0]["nameRu"])

    @allure.step("Предполагаемый результат: {name_movie}")
    def expected_result(self, name_movie: str) -> str:
        """Функция возвращает указанный предполагаемый результат"""
        return (name_movie)

    @allure.step("Поиск фильма по названию: {name_movie}")
    def name_search(self, name_movie: str) -> bool:
        """
        Функция ищет фильм по указанному названию.

        Возвращет True, если результат поиска соответствует
        указанному названию, в противном случае - False.
        """
        headers = {
            "X-API-KEY": self.token,
            "Content-Type": "application/json"
        }
        self.response_name = requests.get(self.base_url + "api/v2.2/"
                                          f"films?keyword={name_movie}",
                                          headers=headers)
        res = json.loads(self.response_name.text)
        if (res["items"][0]["nameRu"]) == name_movie:
            return True
        else:
            return False

    @allure.step("Поиск фильма по несуществующему названию: {name_movie}")
    def neg_name_search(self, name_movie: str) -> bool:
        """
        Функция ищет фильм по указанному несуществующему названию.

        Возвращет True, если результат поиска пустой,
        в противном случае - False.
        """
        headers = {
            "X-API-KEY": self.token,
            "Content-Type": "application/json"
        }
        self.neg_response_name = requests.get(self.base_url + "api/v2.2/"
                                              f"films?keyword={name_movie}",
                                              headers=headers)
        res = json.loads(self.neg_response_name.text)
        if res["total"] == 0:
            return True
        else:
            return False

    @allure.step("Поиск фильма по несуществующему IMDbID: {imdbId_movie}")
    def neg_imdbId_search(self, imdbId_movie: str) -> bool:
        """
        Функция ищет фильм по указанному несуществующему IMDbID.

        Возвращет True, если результат поиска пустой,
        в противном случае - False.
        """
        headers = {
            "X-API-KEY": self.token,
            "Content-Type": "application/json"
        }
        self.neg_response_imdbId = requests.get(self.base_url + "api/v2.2/"
                                                f"films?imdbId={imdbId_movie}",
                                                headers=headers)
        res = json.loads(self.neg_response_imdbId.text)
        if res["total"] == 0:
            return True
        else:
            return False
