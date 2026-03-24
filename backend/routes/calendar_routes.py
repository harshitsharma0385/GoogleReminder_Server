from flask import Blueprint, jsonify
from datetime import datetime
import requests
from config import users_collection

calendar_bp = Blueprint("calendar", __name__)

@calendar_bp.route("/events")
def get_events():
    user = users_collection.find_one()

    if not user:
        return {"error": "No user found"}, 404

    access_token = user.get("access_token")

    url = "https://www.googleapis.com/calendar/v3/calendars/primary/events"

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    params = {
        "maxResults": 10,
        "orderBy": "startTime",
        "singleEvents": True,
        "timeMin": datetime.utcnow().isoformat() + "Z"   # 🔥 VERY IMPORTANT
    }

    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    events = []

    for item in data.get("items", []):
        title = item.get("summary", "No Title")

        start = item.get("start", {})
        date_time = start.get("dateTime") or start.get("date")

        if date_time:
            dt = datetime.fromisoformat(date_time.replace("Z", "+00:00"))

            events.append({
                "title": title,
                "time": dt.strftime("%I:%M %p"),
                "date": dt.strftime("%Y-%m-%d")
            })

    return jsonify(events)

# @calendar_bp.route("/events")
# def get_events():
#     # 🔥 Get user from DB
#     user = users_collection.find_one()

#     if not user:
#         return {"error": "No user found. Please login first."}, 404

#     access_token = user.get("access_token")

#     if not access_token:
#         return {"error": "No access token found."}, 400

#     # 🔥 Google Calendar API
#     url = "https://www.googleapis.com/calendar/v3/calendars/primary/events"

#     headers = {
#         "Authorization": f"Bearer {access_token}"
#     }

#     params = {
#         "maxResults": 10,
#         "orderBy": "startTime",
#         "singleEvents": True
#     }

#     try:
#         response = requests.get(url, headers=headers, params=params)
#         data = response.json()

#         print("EVENTS DATA:", data)

#         return jsonify(data)

#     except Exception as e:
#         print("ERROR:", str(e))
#         return {"error": "Failed to fetch events"}, 500