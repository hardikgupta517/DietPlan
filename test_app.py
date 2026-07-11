import sys
import os

# Add current directory to path so we can import app
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from app import app
from utils import load_data, save_data

def run_tests():
    app.testing = True
    client = app.test_client()

    print("Testing / (landing)")
    rv = client.get('/')
    assert rv.status_code == 200, f"/ failed with {rv.status_code}"

    print("Testing /login")
    rv = client.get('/login')
    assert rv.status_code == 200, f"/login failed with {rv.status_code}"

    print("Testing /login/user")
    rv = client.get('/login/user')
    assert rv.status_code == 200, f"/login/user failed with {rv.status_code}"

    print("Testing /login/nutritionist")
    rv = client.get('/login/nutritionist')
    assert rv.status_code == 200, f"/login/nutritionist failed with {rv.status_code}"

    print("Testing POST /login (user)")
    rv = client.post('/login', data={'role': 'user'})
    assert rv.status_code == 302, f"POST /login user failed with {rv.status_code}"
    assert '/home' in rv.location, f"Redirect location wrong: {rv.location}"

    print("Testing POST /login (nutritionist)")
    rv = client.post('/login', data={'role': 'nutritionist'})
    assert rv.status_code == 302, f"POST /login nutritionist failed with {rv.status_code}"
    assert '/dashboard' in rv.location, f"Redirect location wrong: {rv.location}"

    print("Testing /home")
    rv = client.get('/home')
    assert rv.status_code == 200, f"/home failed with {rv.status_code}"

    print("Testing /dashboard")
    rv = client.get('/dashboard')
    assert rv.status_code == 200, f"/dashboard failed with {rv.status_code}"

    print("Testing POST /generate")
    rv = client.post('/generate', data={
        'budget': '300',
        'region': 'north',
        'diet_type': 'vegetarian',
        'goal': 'weight_loss',
        'duration': '3',
        'medical_conditions': ['diabetes']
    })
    assert rv.status_code == 302, f"POST /generate failed with {rv.status_code}"
    plan_url = rv.location
    print(f"Plan generated, redirecting to {plan_url}")
    
    plan_id = plan_url.split('/')[-1]

    print("Testing /plan/<plan_id>")
    rv = client.get(f'/plan/{plan_id}')
    assert rv.status_code == 200, f"/plan/<plan_id> failed with {rv.status_code}"

    print("Testing /plan/<plan_id>/confirm")
    rv = client.get(f'/plan/{plan_id}/confirm')
    assert rv.status_code == 200, f"/plan/<plan_id>/confirm failed with {rv.status_code}"

    print("Testing POST /plan/<plan_id>/pay")
    rv = client.post(f'/plan/{plan_id}/pay', data={'payment_method': 'card'})
    assert rv.status_code == 200, f"POST /plan/<plan_id>/pay failed with {rv.status_code}"

    print("Testing POST /review/<plan_id>")
    rv = client.post(f'/review/{plan_id}', data={'notes': 'Looks good', 'action': 'approve'})
    assert rv.status_code == 302, f"POST /review/<plan_id> failed with {rv.status_code}"

    print("Testing POST /plan/<plan_id>/complete_day")
    rv = client.post(f'/plan/{plan_id}/complete_day')
    assert rv.status_code == 302, f"POST /plan/<plan_id>/complete_day failed with {rv.status_code}"

    print("Testing POST /delete_plan/<plan_id>")
    rv = client.post(f'/delete_plan/{plan_id}')
    assert rv.status_code == 302, f"POST /delete_plan/<plan_id> failed with {rv.status_code}"

    print("Testing POST /generate (negative budget)")
    rv = client.post('/generate', data={
        'budget': '-500',
        'region': 'south',
        'diet_type': 'non-vegetarian',
        'goal': 'muscle_gain',
        'duration': '6'
    })
    assert rv.status_code == 302
    plan_url2 = rv.location
    plan_id2 = plan_url2.split('/')[-1]
    
    data = load_data()
    plan2 = data['plans'].get(plan_id2)
    assert plan2['cost'] >= 0, f"Cost is negative! {plan2['cost']}"
    
    # cleanup
    client.post(f'/delete_plan/{plan_id2}')
    
    print("All tests passed!")

if __name__ == '__main__':
    run_tests()
