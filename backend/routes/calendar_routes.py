from flask import Blueprint, jsonify, request
import requests
from config import users_collection

calendar_bp = Blueprint("calendar", __name__)


# 📅 GET EVENTS (already working)
@calendar_bp.route("/events")
def get_events():
    user = users_collection.find_one()

    if not user:
        return {"error": "No user found. Please login first."}, 404

    access_token = user.get("access_token")

    if not access_token:
        return {"error": "No access token found."}, 400

    url = "https://www.googleapis.com/calendar/v3/calendars/primary/events"

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    params = {
        "maxResults": 10,
        "orderBy": "startTime",
        "singleEvents": True
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        return jsonify(response.json())

    except Exception as e:
        print("ERROR:", str(e))
        return {"error": "Failed to fetch events"}, 500


# 🔥 ADD EVENT (NEW FEATURE)
@calendar_bp.route("/add-event", methods=["POST"])
def add_event():
    user = users_collection.find_one()

    if not user:
        return {"error": "No user found. Please login first."}, 404

    access_token = user.get("access_token")

    if not access_token:
        return {"error": "No access token found."}, 400

    data = request.json

    # 🧠 Build event object
    event = {
        "summary": data.get("title"),
        "description": data.get("description", ""),
        "start": {
            "dateTime": data.get("start"),
            "timeZone": "Asia/Kolkata"
        },
        "end": {
            "dateTime": data.get("end"),
            "timeZone": "Asia/Kolkata"
        },
        "reminders": {
            "useDefault": False,
            "overrides": [
                {"method": "popup", "minutes": 10}
            ]
        }
    }

    url = "https://www.googleapis.com/calendar/v3/calendars/primary/events"

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, headers=headers, json=event)
        return jsonify(response.json())

    except Exception as e:
        print("ERROR:", str(e))
        return {"error": "Failed to add event"}, 500