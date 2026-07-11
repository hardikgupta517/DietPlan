
import utils
import random

# Test 1 Month
print("Testing 1 Month Subscription...")
input_1 = {
    "budget": "200",
    "region": "north",
    "diet_type": "vegetarian",
    "goal": "weight_loss",
    "duration": "1"
}
id_1 = utils.generate_meal_plan(input_1)
plan_1 = utils.get_plan(id_1)
print(f"Duration: {plan_1['duration']}, Fee: {plan_1['subscription_fee']}")
if plan_1['subscription_fee'] == 500:
    print("PASS: 1 Month Fee Correct")
else:
    print(f"FAIL: Expected 500, got {plan_1['subscription_fee']}")

# Test 3 Months
print("\nTesting 3 Months Subscription...")
input_3 = {
    "budget": "200",
    "region": "north",
    "diet_type": "vegetarian",
    "goal": "weight_loss",
    "duration": "3"
}
id_3 = utils.generate_meal_plan(input_3)
plan_3 = utils.get_plan(id_3)
print(f"Duration: {plan_3['duration']}, Fee: {plan_3['subscription_fee']}")
if plan_3['subscription_fee'] == 1200:
    print("PASS: 3 Months Fee Correct")
else:
    print(f"FAIL: Expected 1200, got {plan_3['subscription_fee']}")

# Test 6 Months
print("\nTesting 6 Months Subscription...")
input_6 = {
    "budget": "200",
    "region": "north",
    "diet_type": "vegetarian",
    "goal": "weight_loss",
    "duration": "6"
}
id_6 = utils.generate_meal_plan(input_6)
plan_6 = utils.get_plan(id_6)
print(f"Duration: {plan_6['duration']}, Fee: {plan_6['subscription_fee']}")
if plan_6['subscription_fee'] == 2000:
    print("PASS: 6 Months Fee Correct")
else:
    print(f"FAIL: Expected 2000, got {plan_6['subscription_fee']}")

# Test Negative Cost Prevention (Regression Check)
print("\nTesting Negative Cost Prevention...")
input_low = {
    "budget": "20",
    "region": "north",
    "diet_type": "vegetarian",
    "goal": "weight_loss",
    "duration": "1"
}
id_low = utils.generate_meal_plan(input_low)
plan_low = utils.get_plan(id_low)
print(f"Budget: 20, Cost: {plan_low['cost']}")
if plan_low['cost'] >= 0:
    print("PASS: Cost is non-negative")
else:
    print(f"FAIL: Cost is negative: {plan_low['cost']}")
