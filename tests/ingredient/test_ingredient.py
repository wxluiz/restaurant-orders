from src.models.ingredient import Ingredient, Restriction  # noqa: F401, E261, E501


# Req 1
def test_ingredient():
    item1 = Ingredient("queijo mussarela")
    item2 = Ingredient("bacon")
    item3 = Ingredient("bacon")

    assert hash(item1) != hash(item2)
    assert hash(item2) == hash(item3)

    assert item2 == item3
    assert item1 != item2
    
    assert item1.name == "queijo mussarela"

    assert repr(item1) == "Ingredient('queijo mussarela')"

    restrictions = {Restriction.LACTOSE, Restriction.ANIMAL_DERIVED}

    assert item1.restrictions == restrictions