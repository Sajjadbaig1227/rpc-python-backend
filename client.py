import requests

SERVER_URL = "https://rpc-python-backend-production.up.railway.app"

def rpc_call(endpoint, payload):
    try:
        response = requests.post(f"{SERVER_URL}/{endpoint}", json=payload, timeout=2)
        response.raise_for_status()
        return response.json()["result"]
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.RequestException as e:
        print("Error:", e)     
if __name__ == "__main__":
    print("add(2,3) =", rpc_call("add", {"x": 2, "y": 3}))
    print("multiply(4,5) =", rpc_call("multiply", {"x": 4, "y": 5}))
