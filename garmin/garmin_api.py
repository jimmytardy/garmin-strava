import os
from .garmin_types import GarminWorkout
from garminconnect import Garmin, GarminConnectConnectionError, GarminConnectTooManyRequestsError
from typing import Optional
from dotenv import load_dotenv

# Charger le fichier .env
load_dotenv()

username = os.getenv("GARMIN_USERNAME")
password = os.getenv("GARMIN_PASSWORD")

# Initialisation du client Garmin
try:
    client = Garmin(username, password)
    client.login()
except (GarminConnectConnectionError, GarminConnectTooManyRequestsError) as err:
    print(f"Erreur de connexion Garmin : {err}")
    client = None
