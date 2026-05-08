from selenium.webdriver.common.by import By


class RecipePageLocators:
    EXIT_BUTTON = (By.XPATH, '//a[normalize-space()="Выход"]')

    CREATE_RECIPE_BUTTON = (By.XPATH, '//a[@href="/recipes/create"]')

    SIGN_IN_BUTTON = (By.XPATH, '//a[@href="/signin"]')
