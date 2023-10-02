from src.models.dish import Dish  # noqa: F401, E261, E501
from src.models.ingredient import Ingredient
import pytest


# Req 2
def test_dish():
    recipe1 = Dish("Pizza", 25.90)
    recipe2 = Dish("Macarronada", 22.90)
    recipe3 = Dish("Macarronada", 22.90)
    ingredient1 = Ingredient("queijo mussarela")

    assert recipe1.name == "Pizza"

    assert hash(recipe1) != hash(recipe2)
    assert hash(recipe2) == hash(recipe3)

    assert recipe2 == recipe3
    assert recipe1 != recipe2

    assert repr(recipe1) == "Dish('Pizza', R$25.90)"

    recipe1.add_ingredient_dependency(ingredient1, 200)

    assert recipe1.get_ingredients() == {ingredient1}
    assert recipe1.get_restrictions() == ingredient1.restrictions

    with pytest.raises(TypeError):
        Dish("Pizza", "one")

    with pytest.raises(ValueError):
        Dish("Pizza", -2)
