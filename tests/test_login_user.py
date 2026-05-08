import allure


from utils.urls import Urls
from utils.data import LOGIN_EMAIL, LOGIN_PASSWORD


class TestLoginPage:
    @allure.title("Авторизация: переход на главную страницу после авторизации")
    def test_login_user_going_to_main_page(self, open_main_page, main_page, login_page):
        main_page.click_login_button()
        login_page.login_user(LOGIN_EMAIL, LOGIN_PASSWORD)
        login_page.wait_for_main_page_opened()
        assert login_page.get_current_url() == Urls.MAIN_PAGE_URL

    @allure.title(
        "Авторизация: отображение кнопки 'Выход' на главной странице после авторизации"
    )
    def test_exit_button_visible_after_login(
        self, open_main_page, main_page, login_page
    ):
        main_page.click_login_button()
        login_page.login_user(LOGIN_EMAIL, LOGIN_PASSWORD)
        main_page.wait_for_exit_button_visible()
        assert main_page.wait_for_exit_button_visible()
