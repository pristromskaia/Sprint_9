from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent

# Данные для логина
LOGIN_EMAIL = "mpristro29@yandex.ru"
LOGIN_PASSWORD = "12091986lf"

# Данные для рецепта
RECIPE_NAME = "Шпинатный мусс"
RECIPE_INGREDIENT_NAME = "шпинат"
RECIPE_INGREDIENT_WEIGHT = "100"
RECIPE_TIME = "15"
RECIPE_DESCRIPTION = "Вкусный и полезный шпинатный мусс, который идеально подходит для тех, кто устал от жизни"

# Путь к файлу
RECIPE_PICTURE_PATH = APP_DIR / "assets" / "spinach.jpeg"
