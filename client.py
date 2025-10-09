import threading
import time
import requests
from vector_clock import ClockRelation, VectorClock

 SERVER_URL = "https://rpc-python-backend-production.up.railway.app"
# SERVER_URL = "http://localhost:8080"

class Client:
    def __init__(self, client_id: str):
        self.id = client_id
        self.clock = VectorClock(self.id)

    def send_request(self):
        """Increment local clock, send to server, merge response clock."""
        self.clock.increment()

        payload = {
            "client_id": self.id,
            "vector_clock": self.clock.serialize(),
        }

        print(f"\n[Client {self.id}] Sending request with clock: {self.clock}")

        response = requests.post(f"{SERVER_URL}/clock", json=payload)
        data = response.json()

        updated_server_clock = data["updated_clock"]
        self.clock.update(updated_server_clock)

        print(f"[Client {self.id}] Received updated clock from server: {updated_server_clock}")
        print(f"[Client {self.id}] Local clock after merge: {self.clock}")

    def simulate_clock_activity(self):
        self.send_request()

   
def rpc_call(endpoint, payload):
    try:
        response = requests.post(f"{SERVER_URL}/{endpoint}", json=payload, timeout=2)
        response.raise_for_status()
        return response.json()["result"]
    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.RequestException as e:
        print("Error:", e)    

def concurrent_demo():
    A = Client("A")
    B = Client("B")

    # --- Step 1: A sends first (A → B)
    A.send_request()
    time.sleep(1.0)

    # --- Step 2: B sends next
    B.send_request()

    relation = A.clock.compare(B.clock.serialize())
    print(f"\n[Compare after first two requests] A vs B → {relation.value}")

    # --- Step 3: Both send almost simultaneously (concurrent)
    t1 = threading.Thread(target=A.send_request)
    t2 = threading.Thread(target=B.send_request)

    t1.start()
    t2.start()
    t1.join()
    t2.join()

    relation2 = A.clock.compare(B.clock.serialize())
    print(f"\n[Compare after concurrent requests] A vs B → {relation2.value}")

    print("\nFinal Vector Clocks:")
    print(f"A: {A.clock}")
    print(f"B: {B.clock}")


if __name__ == "__main__":
    print("-----------------------------Assignment # 1---------------------------")
    print("add(2,3) =", rpc_call("add", {"x": 2, "y": 3}))
    print("multiply(4,5) =", rpc_call("multiply", {"x": 4, "y": 5}))
    print("-----------------------------Assignment # 2---------------------------")
    c1 = Client("A")
    c1.simulate_clock_activity()
    concurrent_demo()
