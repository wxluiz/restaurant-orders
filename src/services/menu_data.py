import csv
from src.models.dish import Dish
from src.models.ingredient import Ingredient


# Req 3
class MenuData:
    def __init__(self, source_path: str) -> None:
        self.dishes = set()

        with open(source_path, encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=',')

            for row in reader:
                dish_name = row["dish"]
                price = float(row["price"])
                ingredient_name = row["ingredient"]
                ingredient_quantity = int(row["recipe_amount"])

                new_dish = Dish(dish_name, price)

                existing_dish = next(
                    (dish for dish in self
                        .dishes if dish.name == dish_name), None
                    )
                
                if existing_dish:
                    ingredient = Ingredient(ingredient_name)

                    existing_dish.add_ingredient_dependency(
                        ingredient, ingredient_quantity
                    )

                else:
                    ingredient = Ingredient(ingredient_name)
                    new_dish.add_ingredient_dependency(
                        ingredient, ingredient_quantity
                    )
                    self.dishes.add(new_dish)



