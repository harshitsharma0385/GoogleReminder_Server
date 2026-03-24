from flask import Blueprint, redirect, request, jsonify
import requests
from config import (
    GOOGLE_CLIENT_ID,
    GOOGLE_CLIENT_SECRET,
    REDIRECT_URI,
    users_collection
)

auth_bp = Blueprint("auth", __name__)

# 🔐 STEP 1: Redirect user to Google login
@auth_bp.route("/login")
def login():
    auth_url = "https://accounts.google.com/o/oauth2/v2/auth"

    params = {
        "client_id": GOOGLE_CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile https://www.googleapis.com/auth/calendar.readonly https://www.googleapis.com/auth/tasks.readonly",
        "access_type": "offline",
        "prompt": "consent"
    }

    request_url = requests.Request("GET", auth_url, params=params).prepare().url
    return redirect(request_url)


# 🔁 STEP 2: Handle Google callback
@auth_bp.route("/callback")
def callback():
    print("FULL URL:", request.url)
    print("ALL ARGS:", request.args)

    code = request.args.get("code")

    print("AUTH CODE:", code)

    if not code:
        return {"error": "No code received"}, 400

    token_url = "https://oauth2.googleapis.com/token"

    data = {
        "code": code,
        "client_id": GOOGLE_CLIENT_ID,
        "client_secret": GOOGLE_CLIENT_SECRET,
        "redirect_uri": REDIRECT_URI,
        "grant_type": "authorization_code"
    }

    try:
        # 🔥 Exchange code for tokens
        token_response = requests.post(token_url, data=data)
        tokens = token_response.json()

        print("TOKEN RESPONSE:", tokens)

        access_token = tokens.get("access_token")

        # 🔥 Fetch user info
        user_info_url = "https://www.googleapis.com/oauth2/v2/userinfo"
        headers = {
            "Authorization": f"Bearer {access_token}"
        }

        user_response = requests.get(user_info_url, headers=headers)
        user_data = user_response.json()

        print("USER DATA:", user_data)

        # 🔥 Save user in MongoDB
        users_collection.update_one(
            {"email": user_data.get("email")},
            {
                "$set": {
                    "name": user_data.get("name"),
                    "email": user_data.get("email"),
                    "picture": user_data.get("picture"),
                    "access_token": tokens.get("access_token"),
                    "refresh_token": tokens.get("refresh_token")
                }
            },
            upsert=True
        )

        # ✅ Final response
        # return jsonify({
        #     "message": "User saved successfully",
        #     "user": user_data
        # })
        return redirect("https://googlereminder-server-frontend.onrender.com/dashboard.html")

    except Exception as e:
        print("ERROR:", str(e))
        return {"error": "Something went wrong"}, 500


# from flask import Blueprint, redirect, request, jsonify
# from config import users_collection
# import requests
# from config import GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, REDIRECT_URI

# auth_bp = Blueprint("auth", __name__)

# # 🔐 STEP 1: Redirect user to Google login
# @auth_bp.route("/login")
# def login():
#     auth_url = "https://accounts.google.com/o/oauth2/v2/auth"

#     params = {
#         "client_id": GOOGLE_CLIENT_ID,
#         "redirect_uri": REDIRECT_URI,
#         "response_type": "code",
#         "scope": "openid email profile https://www.googleapis.com/auth/calendar.readonly https://www.googleapis.com/auth/tasks.readonly",
#         "access_type": "offline",
#         "prompt": "consent"
#     }

#     request_url = requests.Request("GET", auth_url, params=params).prepare().url
#     return redirect(request_url)


# # 🔁 STEP 2: Handle Google callback
# @auth_bp.route("/callback")
# def callback():
#     print("FULL URL:", request.url)
#     print("ALL ARGS:", request.args)

#     code = request.args.get("code")

#     print("AUTH CODE:", code)

#     if not code:
#         return {"error": "No code received"}, 400

#     token_url = "https://oauth2.googleapis.com/token"

#     data = {
#         "code": code,
#         "client_id": GOOGLE_CLIENT_ID,
#         "client_secret": GOOGLE_CLIENT_SECRET,
#         "redirect_uri": REDIRECT_URI,
#         "grant_type": "authorization_code"
#     }

#     try:
#         # 🔥 Exchange code for tokens
#         token_response = requests.post(token_url, data=data)
#         tokens = token_response.json()

#         print("TOKEN RESPONSE:", tokens)

#         access_token = tokens.get("access_token")

#         # 🔥 Fetch user info
#         user_info_url = "https://www.googleapis.com/oauth2/v2/userinfo"
#         headers = {
#             "Authorization": f"Bearer {access_token}"
#         }

#         user_response = requests.get(user_info_url, headers=headers)
#         user_data = user_response.json()

#         print("USER DATA:", user_data)

#         # ✅ Final response
#         return jsonify({
#             "tokens": tokens,
#             "user": user_data
#         })

#     except Exception as e:
#         print("ERROR:", str(e))
#         return {"error": "Something went wrong"}, 500



# # from flask import Blueprint, redirect, request, jsonify
# # import requests
# # from config import GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, REDIRECT_URI

# # auth_bp = Blueprint("auth", __name__)

# # # 🔐 Login route
# # @auth_bp.route("/login")
# # def login():
# #     auth_url = "https://accounts.google.com/o/oauth2/v2/auth"

# #     params = {
# #         "client_id": GOOGLE_CLIENT_ID,
# #         "redirect_uri": REDIRECT_URI,
# #         "response_type": "code",
# #         "scope": "openid email profile https://www.googleapis.com/auth/calendar.readonly https://www.googleapis.com/auth/tasks.readonly",
# #         "access_type": "offline",
# #         "prompt": "consent"
# #     }

# #     request_url = requests.Request("GET", auth_url, params=params).prepare().url
# #     return redirect(request_url)


# # # 🔁 Callback route
# # # @auth_bp.route("/callback")
# # # def callback():
# # #     code = request.args.get("code")

# # #     print("AUTH CODE:", code)

# # #     if not code:
# # #         return {"error": "No code received"}, 400

# # #     token_url = "https://oauth2.googleapis.com/token"

# # #     data = {
# # #         "code": code,
# # #         "client_id": GOOGLE_CLIENT_ID,
# # #         "client_secret": GOOGLE_CLIENT_SECRET,
# # #         "redirect_uri": REDIRECT_URI,
# # #         "grant_type": "authorization_code"
# # #     }

# # #     try:
# # #         token_response = requests.post(token_url, data=data)

# # #         print("TOKEN RESPONSE:", token_response.text)

# # #         return jsonify(token_response.json())

# # #     except Exception as e:
# # #         print("ERROR:", str(e))
# # #         return {"error": "Something went wrong"}, 500

# # @auth_bp.route("/callback")
# # def callback():
# #     print("FULL URL:", request.url)
# #     print("ALL ARGS:", request.args)

# #     code = request.args.get("code")

# #     print("AUTH CODE:", code)

# #     if not code:
# #         return {"error": "No code received"}, 400

# #     token_url = "https://oauth2.googleapis.com/token"

# #     data = {
# #         "code": code,
# #         "client_id": GOOGLE_CLIENT_ID,
# #         "client_secret": GOOGLE_CLIENT_SECRET,
# #         "redirect_uri": REDIRECT_URI,
# #         "grant_type": "authorization_code"
# #     }

# #     token_response = requests.post(token_url, data=data)

# #     print("TOKEN RESPONSE:", token_response.text)

# #     return f"<pre>{token_response.text}</pre>"