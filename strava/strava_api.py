import os
from typing import Tuple
import httpx
from .strava_types import StravaActivity

STRAVA_ACCESS_TOKEN = os.getenv("STRAVA_ACCESS_TOKEN")


async def get_activity(activity_id: int) -> StravaActivity:
    url = f"https://www.strava.com/api/v3/activities/{activity_id}"
    headers = {"Authorization": f"Bearer {STRAVA_ACCESS_TOKEN}"}

    async with httpx.AsyncClient() as client:
        r = await client.get(url, headers=headers)
        r.raise_for_status()
        data = r.json()
        return {
            "id": data["id"],
            "name": data.get("name", ""),
            "type": data.get("type", ""),
            "device_name": data.get("device_name"),
            "external_id": data.get("external_id")
        }


async def is_garmin_workout(activity_id: int) -> Tuple[bool, StravaActivity]:
    """
    Retourne True si l'activité provient de Garmin et est de type entraînement
    """
    activity = await get_activity(activity_id)
    is_garmin = (activity.get("device_name") and "garmin" in activity["device_name"].lower()) \
                or (activity.get("external_id") and activity["external_id"].startswith("garmin"))
    is_workout = activity.get("type") in ["Workout", "Run", "Ride"]
    return is_garmin and is_workout, activity
