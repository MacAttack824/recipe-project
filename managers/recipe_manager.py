from recipe_directory import Recipe
from input_validation import get_float

from repositories.memory_recipe_repo import MemoryRecipeRepo
import elements_of_recipe
import recipe_directory


class RecipeManager:
    def __init__(self, repository):
        self.repository = repository

    def add_recipe(self, name: str):

        ingredients = elements_of_recipe.add_ingredient()
        for ingredient_name, quantity, unit in ingredients:
            print(f"{quantity:g} {unit} of {ingredient_name}")

        pantry_ingredients = elements_of_recipe.add_pantry_ingredient()
        for p_ingredient_name, p_quantity, p_unit in pantry_ingredients:
            print(f"{p_quantity:g} {p_unit} of {p_ingredient_name}")

        cook_time = elements_of_recipe.add_cook_time()

        steps = elements_of_recipe.add_steps()

        cuisine_style = elements_of_recipe.add_cuisine_style()

        sides = elements_of_recipe.add_sides()

        tags = elements_of_recipe.add_tags()

        recipe = Recipe(
            recipe_name=name,
            ingredients=ingredients,
            cook_time=cook_time,
            servings=4,
            steps=steps,
            cuisine_style=cuisine_style,
            recipe_type="main",
            sides=sides,
            # tags=tags,
        )

        saved_rows = self.repository.add_recipe(recipe=recipe)
        recipe.recipe_id = saved_rows[0]["recipe_id"]
        print(f"Saved recipe #{recipe.recipe_id}")
        for step_number, instructions in enumerate(recipe.steps, start=1):
            self.repository.add_step(
                recipe_id=recipe.recipe_id,
                step_number=step_number,
                instructions=instructions,
            )
        for ingredient_name, quantity, unit in ingredients:
            matches = self.repository.find_ingredient(ingredient_name)
            if not matches:
                matches = self.repository.add_ingredient(ingredient_name, "fresh")
            if matches:
                self.repository.add_recipe_ingredient(
                    recipe_id=recipe.recipe_id,
                    ingredient_id=matches[0]["ingredient_id"],
                    quantity=quantity,
                    unit=unit,
                )
        for p_ingredient_name, p_quantity, p_unit in pantry_ingredients:
            p_matches = self.repository.find_ingredient(p_ingredient_name)
            if not p_matches:
                p_matches = self.repository.add_p_ingredient(
                    p_ingredient_name, "pantry"
                )
            if p_matches:
                self.repository.add_p_recipe_ingredient(
                    recipe_id=recipe.recipe_id,
                    p_ingredient_id=p_matches[0]["ingredient_id"],
                    p_quantity=p_quantity,
                    p_unit=p_unit,
                )

        print(f"adding recipe named {name}")

    def view_recipes(self):
        recipes = self.repository.get_all()

        if not recipes:
            print("No recipes found.")
            return

        print("\n********************************************************")
        print("       SAVED RECIPES      ")
        print("**********************************************************")

        for recipe in recipes:
            print(
                f"{recipe.recipe_name.title()} "
                f"- {recipe.cook_time} minutes"
                f" - ID # {recipe.recipe_id}"
                f" - Steps: {len(recipe.steps)}"
            )

        print("**********************************************************\n")

    def delete_recipe(self, recipe_id):
        deleted = self.repository.delete_recipe(recipe_id)

        if deleted:
            recipe = deleted[0]
            name = recipe["recipe_name"].title()

            print("\n*******************************************************")
            print("               RECIPE DELETED")
            print("*******************************************************")
            print(f"Recipe #{recipe_id}: {name} has been removed.")
            print("*******************************************************\n")
        else:
            print(f"\nRecipe #{recipe_id} was not found.\n")


# def view_recipe_details(self, recipe_id):
