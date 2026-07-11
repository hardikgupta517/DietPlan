import json
import os
import uuid
import random
from datetime import datetime

DATA_FILE = 'data.json'

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"plans": {}, "rules": {}, "notifications": []}
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)


def generate_meal_plan(user_input):
    """
    Generates a meal plan based on user input.
    """
    goal = user_input.get('goal', 'maintenance')
    diet_type = user_input.get('diet_type', 'vegetarian')
    region = user_input.get('region', 'north')
    try:
        budget = abs(int(user_input.get('budget', 200) or 200)) # Prevent negative budget
    except (ValueError, TypeError):
        budget = 200

    # Determine target calories
    calories_per_goal = {'weight_loss': 1500, 'muscle_gain': 2500, 'maintenance': 2000}
    target_calories = calories_per_goal.get(goal, 2000)

    # Calculate BMI and Macros
    try:
        weight = float(user_input.get('weight') or 0)
        height_cm = float(user_input.get('height') or 0)
    except (ValueError, TypeError):
        weight = 0
        height_cm = 0
        
    bmi = 0
    bmi_status = "Unknown"
    if weight > 0 and height_cm > 0:
        height_m = height_cm / 100
        bmi = round(weight / (height_m ** 2), 1)
        if bmi < 18.5:
            bmi_status = "Underweight"
        elif 18.5 <= bmi < 25:
            bmi_status = "Normal Weight"
        elif 25 <= bmi < 30:
            bmi_status = "Overweight"
        else:
            bmi_status = "Obese"

    # Macro Breakdown: 50% Carbs, 30% Protein, 20% Fats
    carbs_cal = target_calories * 0.50
    protein_cal = target_calories * 0.30
    fats_cal = target_calories * 0.20
    
    macros = {
        "carbs_g": int(carbs_cal / 4),
        "protein_g": int(protein_cal / 4),
        "fats_g": int(fats_cal / 9)
    }

    # Calculate subscription fee
    try:
        duration = int(user_input.get('duration') or 1)
    except (ValueError, TypeError):
        duration = 1
        
    subscription_fee = 500 # Default 1 month
    if duration == 3:
        subscription_fee = 1200
    elif duration == 6:
        subscription_fee = 2000

    # Expanded Food Database
    breakfast_options = []
    lunch_options = []
    dinner_options = []
    
    # Detailed descriptions
    food_details = {
        "Paratha with Curd": "2 Whole wheat parathas served with 1 cup low-fat curd.",
        "Poha": "Flattened rice cooked with onions, potatoes, and peanuts.",
        "Besan Chilla": "Savory gram flour pancakes with chopped vegetables.",
        "Idli Sambar": "3 Steamed rice cakes served with lentil soup and coconut chutney.",
        "Dosa": "Crispy rice crepe served with potato masala and sambar.",
        "Upma": "Semolina porridge cooked with vegetables and mild spices.",
        "Oats Upma": "Fiber-rich oats cooked with carrots, peas, and beans.",
        "Sandwich": "Whole wheat bread sandwich with cucumber, tomato, and mint chutney.",
        "Boiled Eggs": "2 Boiled eggs seasoned with black pepper.",
        "Rajma Chawal": "Kidney beans curry served with steamed basmati rice.",
        "Dal Makhani + Roti": "Creamy black lentil curry served with 2 whole wheat rotis.",
        "Aloo Gobi + Roti": "Potato and cauliflower stir-fry served with 2 rotis.",
        "Sambar Rice": "Rice cooked with lentils and mixed vegetables.",
        "Curd Rice": "Soft rice mixed with curd and tempered with mustard seeds.",
        "Lemon Rice": "Tangy rice flavored with lemon juice and turmeric.",
        "Rice + Dal + Sabzi": "Balanced meal with steamed rice, yellow dal, and seasonal vegetable.",
        "Roti + Dal + Sabzi": "2 Rotis served with dal and mixed vegetable sabzi.",
        "Chicken Curry + Rice": "Spicy chicken curry served with steamed rice.",
        "Mix Veg + Roti": "Mixed vegetable curry served with 2 rotis.",
        "Dal Tadka + Rice": "Yellow lentil curry with garlic tempering served with rice.",
        "Paneer Bhurji + Roti": "Scrambled cottage cheese with spices served with 2 rotis.",
        "Rasam Rice": "Spicy tamarind soup served with rice.",
        "Chapati + Kurma": "2 Chapatis served with mixed vegetable coconut curry.",
        "Vegetable Stew + Appam": "Mild coconut milk stew served with fermented rice pancakes.",
        "Khichdi": "Comforting rice and lentil porridge.",
        "Soup + Salad": "Tomato soup served with fresh garden salad.",
        "Egg Curry + Roti": "Boiled eggs in spicy gravy served with 2 rotis."
    }

    if region == 'north':
        breakfast_options = ["Paratha with Curd", "Poha", "Besan Chilla"]
        lunch_options = ["Rajma Chawal", "Dal Makhani + Roti", "Aloo Gobi + Roti"]
        dinner_options = ["Mix Veg + Roti", "Dal Tadka + Rice", "Paneer Bhurji + Roti"]
    elif region == 'south':
        breakfast_options = ["Idli Sambar", "Dosa", "Upma"]
        lunch_options = ["Sambar Rice", "Curd Rice", "Lemon Rice"]
        dinner_options = ["Rasam Rice", "Chapati + Kurma", "Vegetable Stew + Appam"]
    else: # Default/Mixed
        breakfast_options = ["Oats Upma", "Sandwich", "Boiled Eggs"]
        lunch_options = ["Rice + Dal + Sabzi", "Roti + Dal + Sabzi"]
        dinner_options = ["Khichdi", "Soup + Salad"]

    if diet_type == 'non-vegetarian':
        lunch_options.append("Chicken Curry + Rice")
        dinner_options.append("Egg Curry + Roti")
    
    # Select meals
    bf = random.choice(breakfast_options)
    ln = random.choice(lunch_options)
    dn = random.choice(dinner_options)

    # Generate the plan
    plan_id = str(uuid.uuid4())
    
    # Calculate cost safely
    estimated_cost = max(0, budget - random.randint(10, 50))
    if budget < 50: # Handle very low budget edge case
        estimated_cost = budget 

    # Generate Patient ID (PID-XXXX)
    pid = f"PID-{random.randint(1000, 9999)}"
    
    # Store name if provided (fallback to 'Guest')
    user_name = user_input.get('name', 'Guest')
    
    # Update user details with generated PID
    user_input['patient_id'] = pid
    user_input['name'] = user_name

    plan = {
        "id": plan_id,
        "patient_id": pid, # Top-level access for easier dashboard display
        "user_name": user_name, # Top-level access
        "user_details": user_input,
        "generated_at": datetime.now().isoformat(),
        "status": "AI-Generated",
        "calories": target_calories,
        "bmi": bmi,
        "bmi_status": bmi_status,
        "macros": macros,
        "cost": estimated_cost,
        "subscription_fee": subscription_fee,
        "duration": duration,
        "meals": {
            "breakfast": f"{bf} - {food_details.get(bf, '')}",
            "lunch": f"{ln} - {food_details.get(ln, '')}",
            "snack_1": "Fruit (Apple/Banana) - 1 Medium piece (approx 100 cal)",
            "dinner": f"{dn} - {food_details.get(dn, '')}",
            "snack_2": "Green Tea + Roasted Chana - 1 Cup tea + 1/2 cup chana"
        },
        "grocery_list": [
            "Rice (1kg) - 3500 cal", 
            "Dal (500g) - 1700 cal", 
            "Vegetables (Seasonal) - 500 cal", 
            "Oil (1L) - 9000 cal", 
            "Spices (Mix) - 0 cal",
            "Fruits (1 Dozen) - 1000 cal",
            "Milk/Curd (1L) - 600 cal"
        ],
        "nutritionist_notes": "",
        "current_day": 0 # Start at Day 0 (Trial)
    }

    # Check for medical conditions to flag for review
    # Handle list or string input for medical_conditions
    medical_conditions = user_input.get('medical_conditions')
    has_condition = False
    
    if isinstance(medical_conditions, list):
         if "none" not in medical_conditions and len(medical_conditions) > 0:
             has_condition = True
    elif isinstance(medical_conditions, str):
        if medical_conditions.lower() != "none" and medical_conditions.strip() != "":
            has_condition = True

    if has_condition:
        plan['status'] = "Pending Review"
    
    # Save to DB
    data = load_data()
    data['plans'][plan_id] = plan
    save_data(data)
    
    return plan_id

def get_plan(plan_id):
    data = load_data()
    return data['plans'].get(plan_id)

def get_pending_plans():
    data = load_data()
    return {k: v for k, v in data['plans'].items() if v['status'] in ['Pending Review', 'Pending Approval']}

def update_plan(plan_id, updates):
    data = load_data()
    if plan_id in data['plans']:
        data['plans'][plan_id].update(updates)
        save_data(data)
        return True
    return False

def delete_plan(plan_id):
    data = load_data()
    if plan_id in data['plans']:
        del data['plans'][plan_id]
        save_data(data)
        return True
    return False

def get_notifications():
    data = load_data()
    return data.get('notifications', [])

def mark_notifications_read():
    data = load_data()
    if 'notifications' in data:
        for n in data['notifications']:
            n['read'] = True
        save_data(data)

def delete_read_notifications():
    data = load_data()
    if 'notifications' in data:
        data['notifications'] = [n for n in data['notifications'] if not n.get('read', False)]
        save_data(data)
