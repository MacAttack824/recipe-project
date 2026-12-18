from urllib import response
from recipe_directory import Recipe, print_out
from supabase_client import supabase


class SupabaseRecipeRepo:
    def get_all(self):
        response = supabase.table("recipes").select("*").execute()

        recipes = []
        for row in response.data:

            recipe = Recipe(
                recipe_name=row["recipe_name"],
                cook_time=row["cook_time"],
                cuisine_style=row["cuisine_style"],
                servings=row["servings"],
                recipe_type=row["recipe_type"],
                recipe_id=row["recipe_id"],
                steps=self.get_steps(row["recipe_id"]),
            )
            recipes.append(recipe)

        return recipes

    def delete_recipe(self, recipe_id: int):
        response = (
            supabase.table("recipes").delete().eq("recipe_id", recipe_id).execute()
        )

        return response.data

    def add_recipe(self, recipe):
        response = (
            supabase.table("recipes")
            .insert(
                {
                    "recipe_name": recipe.recipe_name,
                    #                  "pantry_ingredients": recipe.pantry_ingredients,
                    #                   "ingredients": recipe.ingredients,
                    "cook_time": recipe.cook_time,
                    #                   "steps": recipe.steps,
                    "cuisine_style": recipe.cuisine_style,
                    "servings": recipe.servings,
                    "recipe_type": recipe.recipe_type,
                }
            )
            .execute()
        )

        return response.data

    def add_step(self, recipe_id: int, step_number: int, instructions: str):
        response = (
            supabase.table("steps")
            .insert(
                {
                    "recipe_id": recipe_id,
                    "step_number": step_number,
                    "step_title": f"Step {step_number}",
                    "instructions": instructions,
                }
            )
            .execute()
        )

        return response.data

    def get_steps(self, recipe_id: int):
        response = (
            supabase.table("steps")
            .select("*")
            .eq("recipe_id", recipe_id)
            .order("step_number")
            .execute()
        )
        return [row["instructions"] for row in response.data]

    def add_ingredient(self, ingredient_name: str, ingredient_type: str):
        response = (
            supabase.table("ingredients")
            .insert(
                {
                    "ingredient_name": ingredient_name,
                    "ingredient_type": ingredient_type,
                }
            )
            .execute()
        )
        return response.data

    def add_p_ingredient(self, p_ingredient_name: str, ingredient_type: str):
        response = (
            supabase.table("ingredients")
            .insert(
                {
                    "ingredient_name": p_ingredient_name,
                    "ingredient_type": ingredient_type,
                }
            )
            .execute()
        )
        return response.data

    def find_ingredient(self, ingredient_name: str):
        response = (
            supabase.table("ingredients")
            .select("ingredient_id")
            .eq("ingredient_name", ingredient_name)
            .execute()
        )
        return response.data

    def add_recipe_ingredient(
        self, recipe_id: int, ingredient_id: int, quantity: float, unit: str
    ):
        response = (
            supabase.table("recipe_ingredients")
            .insert(
                {
                    "recipe_id": recipe_id,
                    "ingredient_id": ingredient_id,
                    "quantity": quantity,
                    "measurement_unit": unit,
                }
            )
            .execute()
        )
        return response.data

    def add_p_recipe_ingredient(
        self, recipe_id: int, p_ingredient_id: int, p_quantity: float, p_unit: str
    ):
        response = (
            supabase.table("recipe_ingredients")
            .insert(
                {
                    "recipe_id": recipe_id,
                    "ingredient_id": p_ingredient_id,
                    "quantity": p_quantity,
                    "measurement_unit": p_unit,
                }
            )
            .execute()
        )
        return response.data
