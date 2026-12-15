from typing import Optional


def print_out(recipes):
    print("************************")
    for recipe in recipes:
        print(recipe.recipe_name)
        print(f"This recipe takes about {recipe.cook_time} minutes to cook")
        print(f"This recipe has {len(recipe.steps)} steps")
        print("************************")


class Recipe:
    def __init__(
        self,
        recipe_name: str,
        cook_time: int,
        servings: int,
        cuisine_style: str,
        recipe_type: str,
        source_recipe_number: Optional[str] = None,
        ingredients: Optional[list["Ingredient"]] = None,
        steps: Optional[list[str]] = None,
        sides: Optional[list[str]] = None,
        recipe_id: Optional[int] = None,
    ):
        self.recipe_name = recipe_name
        self.cook_time = cook_time
        self.servings = servings
        self.cuisine_style = cuisine_style
        self.recipe_type = recipe_type
        self.source_recipe_number = source_recipe_number
        self.ingredients = ingredients if ingredients is not None else []
        self.steps = steps if steps is not None else []
        self.sides = sides if sides is not None else []
        self.recipe_id = recipe_id


class Ingredient:
    def __init__(
        self,
        ingredient_name: str,
        ingredient_type=None,
        ingredient_quantity=None,
        ingredient_unit=None,
        ing_preparation_notes: Optional[str] = None,
    ):
        self.ingredient_name = ingredient_name
        self.ingredient_type = ingredient_type
        self.ingredient_quantity = ingredient_quantity
        self.ingredient_unit = ingredient_unit
        self.ing_preparation_notes = ing_preparation_notes


# sample trying some stuff

if __name__ == "__main__":
    # Put your sample list and print_out() call here.
    test_recipes = [
        Recipe(
            "Tacos",
            20,
            4,
            "Mexican",
            "Main",
            steps=["Cook the filling", "Fill the tortillas"],
        ),
        Recipe(
            "Spaghetti",
            25,
            4,
            "Italian",
            "Main",
            steps=[
                "Cook pasta",
                "Cook meat(s)",
                "Add sauce to meat",
                "drain pasta and combine all ingredients",
            ],
        ),
    ]
    print_out(test_recipes)
