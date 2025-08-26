import os
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

from strava.strava_api import is_garmin_workout

load_dotenv()
VERIFY_TOKEN = os.getenv("STRAVA_VERIFY_TOKEN")

app = FastAPI()


@app.get("/strava/webhook")
async def verify_subscription(
        hub_mode: str = None,
        hub_verify_token: str = None,
        hub_challenge: str = None
):
    if hub_mode == "subscribe" and hub_verify_token == VERIFY_TOKEN:
        return JSONResponse(content={"hub.challenge": hub_challenge})
    return JSONResponse(content={"error": "Invalid verification"}, status_code=403)


@app.post("/strava/webhook")
async def handle_event(request: Request):
    event = await request.json()
    print("📩 Nouvel événement reçu :", event)

    if event.get("object_type") == "activity" and event.get("aspect_type") == "create":
        activity_id = event.get("object_id")
        is_garmin, activity_data = await is_garmin_workout(activity_id)

        if is_garmin:
            print(f"✅ Activité Garmin détectée : {activity_data['name']}")
            # Récupérer éventuellement le workout Garmin correspondant
            workout = get_workout_details(activity_id)
            print(f"🔹 Détails Garmin : {workout}")

    return JSONResponse(content={"status": "ok"})
