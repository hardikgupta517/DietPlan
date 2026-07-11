import urllib.request
import urllib.parse
import urllib.error

def debug_request():
    url = "http://127.0.0.1:5000/generate"
    data = urllib.parse.urlencode({
        "budget": "200",
        "region": "north",
        "diet_type": "vegetarian",
        "goal": "weight_loss",
        "duration": "1",
        "medical_conditions": "none"
    }).encode()

    try:
        req = urllib.request.Request(url, data=data, method="POST")
        with urllib.request.urlopen(req) as response:
            print(f"Response Code: {response.getcode()}")
            print(response.read().decode())
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code}")
        print(e.read().decode())
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_request()
