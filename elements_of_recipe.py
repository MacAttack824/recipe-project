def add_pantry_ingredient():
    pantry_ingredients = []
    print("now adding pantry ingredients...")
    while True:
        new_pantry_ingredient = input(
            "What pantry ingredients are needed? Type done to finish: "
        )
        if new_pantry_ingredient == "done" or new_pantry_ingredient == "":
            break
        else:
            pantry_ingredients.append(new_pantry_ingredient)
    filtered_pantry_ingredients = [
        item for item in pantry_ingredients if item not in ("")
    ]
    pantry_ingredients = filtered_pantry_ingredients
    print("...finished adding pantry ingredients")
    return pantry_ingredients


def add_ingredient():
    ingredients = []
    print("adding ingredients...")
    while True:
        new_ingredient = input(
            "What fresh ingredients do you need to purchase? Type done to finish: "
        )
        if new_ingredient == "done" or new_ingredient == "":
            break
        else:
            quantity = input(f"How much {new_ingredient}? Enter just the number: ")
            try:
                quantity = float(quantity)
            except ValueError:
                print("Enter a number, like 2 or 0.5. Let's try that ingredient again.")
                continue
            unit = input(f"What unit? (e.g., cups, ounces, or cloves): ")
            ingredients.append((new_ingredient, quantity, unit))

    print("...finished adding ingredients")
    return ingredients


def add_cook_time():
    while True:
        try:
            cook_time = int(
                input("How long does this meal take to prepare? (in minutes): ")
            )
            break
        except ValueError:
            print("Please enter time in minutes")
    return cook_time


def add_steps():
    steps = []
    print("Creating Steps...")
    while True:
        new_step = input("Describe each step and hit enter. Type done to finish: ")
        if new_step == "done" or new_step == "":
            break
        else:
            steps.append(new_step)
    filtered_steps = [item for item in steps if item not in ("")]
    steps = filtered_steps
    print("...finished adding steps")
    return steps


def add_sides():
    sides = []
    print("Creating a list of sides...")
    while True:
        new_side = input("Add sides to go with the main dish. Type done to finish: ")
        if new_side == "done" or new_side == "":
            break
        else:
            sides.append(new_side)
    filtered_sides = [item for item in sides if item not in ("")]
    sides = filtered_sides
    print("...finished adding sides")
    return sides


def add_tags():
    tags = []
    print("Creating a list of tags...")
    while True:
        new_tag = input(
            "Add tags that recipes can be filtered by. Type done to finish: "
        )
        if new_tag == "done" or new_tag == "":
            break
        else:
            tags.append(new_tag)
    filtered_tags = [item for item in tags if item not in ("")]
    tags = filtered_tags
    print("...finished adding tags")
    return tags


def add_cuisine_style():
    cuisine_style = input(
        "What kind of meal is this? (Italian, Mexican, American, etc.): "
    )
    return cuisine_style
