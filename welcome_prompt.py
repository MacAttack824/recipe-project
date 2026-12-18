import sys
from managers.recipe_manager import RecipeManager
from input_validation import get_float

# from repositories.memory_recipe_repo import MemoryRecipeRepo
from repositories.supabase_recipe_repo import SupabaseRecipeRepo
from meal_planner import MealPlanner

repo = SupabaseRecipeRepo()
recipe_manager = RecipeManager(repository=repo)


def welcome_prompt():
    print("\nWelcome to the Recipe Manager!")
    print(
        "\nYou can Meal Plan, Add recipes, View recipes, Edit recipes, and Delete recipes."
    )
    print(
        "*******************************************************************************"
    )
    desire = input(
        "What would you like to do today? Type a number for meals to plan or Type VIEW, ADD, EDIT, or DELETE: "
    )

    if desire.lower() == "add":
        print("Great! Let's add a new recipe!")
        name = input("Enter the name of the recipe: ")
        recipe_manager.add_recipe(name=name)

    elif desire.lower() == "edit":
        print("Ok! Let's edit a recipe!")
        # repo.edit()
        print("Editing isn't available yet!")

    elif desire.lower() == "delete":
        print("Was it bad!? Let's delete a recipe!")

        recipe_manager.view_recipes()
        try:
            recipe_id = int(input("Enter the ID of the recipe you want to delete: "))
        except ValueError:
            print("Enter a recipe ID from the list")
        else:
            recipe_manager.delete_recipe(recipe_id=recipe_id)

    elif desire.lower() == "view":
        print("Let's see what recipes we have already!")
        recipe_manager.view_recipes()

        # view_recipe_details = get_float(
        #     "Would you like more details on a recipe? Enter the ID# "
        # )

    elif (
        desire == "1"
        or desire == "2"
        or desire == "3"
        or desire == "4"
        or desire == "5"
        or desire == "6"
        or desire == "7"
    ):
        print(f"Great! Let's plan meals for {desire} days!")
        desire_int = int(desire)
        days = desire_int
        meal_planner = MealPlanner(repo)
        try:
            meal_plan = meal_planner.generate_meal_plan(days)
        except ValueError as error:
            print(error)
        else:
            for day, recipe in enumerate(meal_plan, start=1):
                print(f"Day {day}: {recipe.recipe_name.title()}")

    elif desire.lower() == "exit":
        print("Goodbye!")
        sys.exit()
    else:
        print("I didn't understand that. Please try again.")
