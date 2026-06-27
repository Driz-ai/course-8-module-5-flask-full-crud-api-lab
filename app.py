from flask import Flask, jsonify, request

app = Flask(__name__)

# Event class
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}


# In-memory database
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]


# ✅ 1. Welcome route
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to Events API"}), 200


# ✅ 2. GET all events (REQUIRED by tests)
@app.route("/events", methods=["GET"])
def get_events():
    return jsonify([e.to_dict() for e in events]), 200


# ✅ 3. CREATE event
@app.route("/events", methods=["POST"])
def create_event():
    data = request.get_json()

    if not data or "title" not in data:
        return jsonify({"error": "title is required"}), 400

    new_id = max(e.id for e in events) + 1 if events else 1

    new_event = Event(new_id, data["title"])
    events.append(new_event)

    return jsonify(new_event.to_dict()), 201


# ✅ 4. UPDATE event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    data = request.get_json()

    event = next((e for e in events if e.id == event_id), None)

    if not event:
        return jsonify({"error": "Event not found"}), 404

    if data and "title" in data:
        event.title = data["title"]

    return jsonify(event.to_dict()), 200


# ✅ 5. DELETE event
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    event = next((e for e in events if e.id == event_id), None)

    if not event:
        return jsonify({"error": "Event not found"}), 404

    events.remove(event)

    return "", 204


if __name__ == "__main__":
    app.run(debug=True)