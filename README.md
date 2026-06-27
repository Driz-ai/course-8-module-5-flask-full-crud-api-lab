📘 Module Lab: Building Full CRUD RESTful APIs with Flask
🎯 Learning Objectives

By the end of this lab, you will be able to:

Build RESTful APIs using Flask
Implement full CRUD operations (Create, Update, Delete)
Handle JSON input using request.get_json()
Simulate backend storage using in-memory Python objects
Return proper HTTP status codes and JSON responses
📌 Project Overview

You will build a simple Event Management API that allows users to:

➕ Create events (POST)
✏️ Update events (PATCH)
❌ Delete events (DELETE)

This project uses an in-memory list instead of a database to simulate backend behavior.

⚙️ Setup Instructions
Install Flask
pip install flask
Run the Application
python app.py

Server runs at:

http://localhost:5000
🏗️ Data Model
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}
💾 In-Memory Database
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]
🚀 API ENDPOINTS
➕ CREATE EVENT

POST /events

Request:

{
  "title": "Hackathon"
}

Response:

201 Created
✏️ UPDATE EVENT

PATCH /events/<id>

Request:

{
  "title": "Hackathon 2025"
}

Response:

200 OK
404 Not Found (if event doesn't exist)
❌ DELETE EVENT

DELETE /events/<id>

Response:

204 No Content
404 Not Found
🧪 TESTING

Run tests:

pytest
📌 BEST PRACTICES
Always validate JSON input
Use correct HTTP status codes
Keep routes RESTful (/events)
Return structured JSON responses
🚀 OPTIONAL IMPROVEMENTS
Add database (SQLite / PostgreSQL)
Use SQLAlchemy ORM
Add authentication (JWT)
Split into Blueprints