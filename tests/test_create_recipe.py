import allure

from utils.urls import Urls
from utils.data import (
    RECIPE_NAME,
    RECIPE_INGREDIENT_NAME,
    RECIPE_INGREDIENT_WEIGHT,
    RECIPE_TIME,
    RECIPE_DESCRIPTION,
    RECIPE_PICTURE_PATH,
)


class TestCreateRecipePage:

    @allure.title("Создание рецепта: отображение названия созданного рецепта")
    def test_create_recipe_name_visible(
        self,
        open_main_page,
        authorized_user,
        main_page,
        create_recipe_page,
    ):
        main_page.click_create_recipe_button()
        create_recipe_page.create_recipe(
            RECIPE_NAME,
            RECIPE_INGREDIENT_NAME,
            RECIPE_INGREDIENT_WEIGHT,
            RECIPE_TIME,
            RECIPE_DESCRIPTION,
            RECIPE_PICTURE_PATH,
        )
        assert create_recipe_page.wait_for_recipe_title_visible(RECIPE_NAME)

    @allure.title("Создание рецепта: отображение карточки созданного рецепта")
    def test_create_recipe_card_visible(
        self,
        open_main_page,
        authorized_user,
        main_page,
        create_recipe_page,
    ):
        main_page.click_create_recipe_button()
        create_recipe_page.create_recipe(
            RECIPE_NAME,
            RECIPE_INGREDIENT_NAME,
            RECIPE_INGREDIENT_WEIGHT,
            RECIPE_TIME,
            RECIPE_DESCRIPTION,
            RECIPE_PICTURE_PATH,
        )
        assert create_recipe_page.wait_for_add_to_shopping_button_visible()
