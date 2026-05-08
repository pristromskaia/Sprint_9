import allure


from pages.base_page import BasePage
from locators.recipe_page_locators import RecipePageLocators


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Ожидание отображения кнопки "Выход"')
    def wait_for_exit_button_visible(self):
        return self.wait_for_element_visible(RecipePageLocators.EXIT_BUTTON)

    @allure.step('Нажатие на кнопку "Создать рецепт" на главной странице')
    def click_create_recipe_button(self):
        self.click(RecipePageLocators.CREATE_RECIPE_BUTTON)

    @allure.step("Нажатие на кнопку Войти")
    def click_login_button(self):
        self.click(RecipePageLocators.SIGN_IN_BUTTON)
