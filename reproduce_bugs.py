
import utils
import random

# Mock user input with None budget
user_input_none = {
    "budget": None,
    "region": "north",
    "diet_type": "vegetarian",
    "goal": "weight_loss"
}

print("Testing budget=None...")
try:
    utils.generate_meal_plan(user_input_none)
    print("PASS: budget=None handled (unexpected)")
except Exception as e:
    print(f"FAIL: budget=None caused error: {e}")

# Mock user input with empty string budget
user_input_empty = {
    "budget": "",
    "region": "north",
    "diet_type": "vegetarian",
    "goal": "weight_loss"
}

print("\nTesting budget=''...")
try:
    utils.generate_meal_plan(user_input_empty)
    print("PASS: budget='' handled (unexpected)")
except Exception as e:
    print(f"FAIL: budget='' caused error: {e}")

# Mock user input with low budget
user_input_low = {
    "budget": "20",
    "region": "north",
    "diet_type": "vegetarian",
    "goal": "weight_loss"
}

print("\nTesting low budget...")
try:
    plan_id = utils.generate_meal_plan(user_input_low)
    plan = utils.get_plan(plan_id)
    print(f"Budget: 20, Cost: {plan['cost']}")
    if plan['cost'] < 0:
        print("FAIL: Negative cost generated")
    else:
        print("PASS: Cost is positive")
except Exception as e:
    print(f"ERROR: {e}")
