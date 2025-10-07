# server.py
from flask import Flask, request, jsonify
from vector_clock import VectorClock
app = Flask(__name__)

SERVER_ID = "Server"
server_clock = VectorClock(SERVER_ID)

@app.route("/add", methods=["POST"])
def add():
    data = request.get_json()
    x = data.get("x")
    y = data.get("y")
    return jsonify({"result": x + y})

@app.route("/multiply", methods=["POST"])
def multiply():
    data = request.get_json()
    x = data.get("x")
    y = data.get("y")
    return jsonify({"result": x * y})

@app.route("/increment", methods=["POST"])
def increment_clock():
    data = request.get_json()
    nodeId = data.get("node_id")
    vectorClock = vectorClocksMap[nodeId]
    vectorClock.increment()
    vectorClock.clock

    return jsonify({"result": vectorClock.clock})


@app.route("/clock", methods=["POST"])
def handle_rpc():
    data = request.get_json(force=True)
    client_id = data.get("client_id", "UnknownClient")
    client_clock = data.get("vector_clock", {})

    # Merge client clock and increment server's own
    server_clock.update(client_clock)
    server_clock.increment()

    print(f"\n[RPC Received] From: {client_id}")
    print(f"Client Clock: {client_clock}")
    print(f"Updated Server Clock: {server_clock}")

    return jsonify({
        "server_id": SERVER_ID,
        "updated_clock": server_clock.serialize()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
