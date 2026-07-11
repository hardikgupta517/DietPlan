from flask import Flask, render_template, request, redirect, url_for
from utils import generate_meal_plan, get_plan, get_pending_plans, update_plan, save_data, load_data

app = Flask(__name__)

@app.route('/')
def landing():
    return render_template('landing.html')

@app.route('/login')
def login_choice():
    return render_template('login_selection.html')

@app.route('/login/user')
def login_user():
    return render_template('login_user.html')

@app.route('/login/nutritionist')
def login_nutritionist():
    return render_template('login_nutritionist.html')

@app.route('/login', methods=['POST'])
def login_post():
    role = request.form.get('role')
    if role == 'nutritionist':
        return redirect(url_for('dashboard'))
    else:
        return redirect(url_for('home'))

@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    # Handle multi-select for medical conditions
    medical_conditions = request.form.getlist('medical_conditions')
    other_condition = request.form.get('other_condition')
    
    if other_condition and other_condition.strip():
        medical_conditions.append(other_condition.strip())
        
    user_input = {
        "budget": request.form.get('budget'),
        "region": request.form.get('region'),
        "diet_type": request.form.get('diet_type'),
        "goal": request.form.get('goal'),
        "duration": request.form.get('duration'),
        "medical_conditions": medical_conditions, # Pass list
        "allergies": request.form.get('allergies'),
        "weight": request.form.get('weight'),
        "height": request.form.get('height')
    }
    plan_id = generate_meal_plan(user_input)
    return redirect(url_for('view_plan', plan_id=plan_id))

@app.route('/logout')
def logout():
    return redirect(url_for('landing'))

@app.route('/plan/<plan_id>')
def view_plan(plan_id):
    plan = get_plan(plan_id)
    if not plan:
        return "Plan not found", 404
    return render_template('plan.html', plan=plan, logged_in=True)

@app.route('/plan/<plan_id>/confirm')
def confirm_plan(plan_id):
    plan = get_plan(plan_id)
    if not plan:
        return "Plan not found", 404
    return render_template('payment.html', plan=plan, logged_in=True)

@app.route('/dashboard')
def dashboard():
    pending_plans = get_pending_plans()
    return render_template('dashboard.html', plans=pending_plans, logged_in=True)

@app.route('/register', methods=['GET', 'POST'])
def register_user():
    if request.method == 'GET':
        return render_template('register_user.html')
    # POST
    # Redirect to plan generator (home)
    # In a real app we'd save the user here. For MVP we pass name via query or rely on next step.
    return redirect(url_for('home'))

@app.route('/review/<plan_id>', methods=['POST'])
def review_plan(plan_id):
    notes = request.form.get('notes')
    action = request.form.get('action') # 'approve' or 'save_edits'
    
    if action == 'approve':
        update_plan(plan_id, {"status": "Nutritionist Verified", "nutritionist_notes": notes})
        return redirect(url_for('dashboard'))
        
    # Save edits logic (if any specific implementation needed, else just redirect)
    if notes:
        update_plan(plan_id, {"nutritionist_notes": notes})
        
    return redirect(url_for('dashboard'))

@app.route('/plan/<plan_id>/pay', methods=['POST'])
def process_payment(plan_id):
    # Mock payment processing
    payment_method = request.form.get('payment_method')
    
    # Update plan status
    # Per requirement: "waiting for approval" 
    update_plan(plan_id, {"status": "Pending Approval"})
    
    return render_template('payment_success.html', logged_in=True)

@app.route('/delete_plan/<plan_id>', methods=['POST'])
def delete_plan_route(plan_id):
    from utils import delete_plan
    delete_plan(plan_id)
    return redirect(url_for('dashboard'))

@app.route('/plan/<plan_id>/complete_day', methods=['POST'])
def complete_day(plan_id):
    plan = get_plan(plan_id)
    if plan:
        current_day = plan.get('current_day', 0)
        try:
            total_days = int(plan.get('duration', 1)) * 30
        except (ValueError, TypeError):
            total_days = 30
        
        # Trial Day Gating
        if current_day == 0:
            if plan.get('status') == 'Pending Approval':
                # User has paid, waiting for nutritionist
                pass # Don't update day, just return to plan view
            elif plan.get('status') != 'Nutritionist Verified':
                 # Not allowed to proceed
                 # Redirect to payment/confirmation page
                 return redirect(url_for('confirm_plan', plan_id=plan_id))
            elif plan.get('status') == 'Nutritionist Verified' and current_day < total_days:
                 update_plan(plan_id, {"current_day": current_day + 1})
        elif current_day < total_days:
            update_plan(plan_id, {"current_day": current_day + 1})
            
    return redirect(url_for('view_plan', plan_id=plan_id))

if __name__ == '__main__':
    app.run(debug=True)
