# flask_server.py
from flask import Flask, request
import requests, json, time, os

app = Flask(name)

CLIENT_ID = os.environ.get("STRAVA_CLIENT_ID")
CLIENT_SECRET = os.environ.get("STRAVA_CLIENT_SECRET")
REDIRECT_URI = os.environ.get("REDIRECT_URI")  # example: https://your-app.onrender.com/authorized
USERS_FILE = "users.json"

def load_users():
    try:
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2, ensure_ascii=False)

@app.route("/")
def home():
    return "<h3>✅ RideStoryBot Server is running...</h3>"

@app.route("/authorized")
def authorized():
    code = request.args.get("code")
    state = request.args.get("state")  # telegram user id passed as state
    if not code:
        return "❌ No code provided", 400
    token_resp = requests.post(
        "https://www.strava.com/oauth/token",
        data={
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "code": code,
            "grant_type": "authorization_code"
        },
        timeout=15
    )
    if token_resp.status_code != 200:
        return f"❌ Strava error: {token_resp.text}", 400
    data = token_resp.json()
    users = load_users()
    users[str(state)] = {
        "athlete_id": data["athlete"]["id"],
        "access_token": data["access_token"],
        "refresh_token": data["refresh_token"],
        "expires_at": data["expires_at"],
        "updated_at": int(time.time())
    }
    save_users(users)
    return """
    <h2>✅ اتصال شما به RideStoryBot انجام شد.</h2>
    <p>به تلگرام برگردید و لینک فعالیت‌تان را برای ربات بفرستید.</p>
    """

if name == "main":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))