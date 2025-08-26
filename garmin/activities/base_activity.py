import abc
import json
import os

from dotenv import load_dotenv

# from garmin.garmin_api import client
client = {}
load_dotenv()

class GarminBaseActivity(abc.ABC):

    def __init__(self, activity):
        self.activity = activity

    @abc.abstractmethod
    def get_garmin_description(self, activity):
        pass

    def _get_exercices(self):
        workout_id = self.activity.get('workoutId')
        if not workout_id:
            return None

        # Mode DEV : utiliser le cache si possible
        if os.getenv("APP_ENV") == "DEV":
            # Nom du fichier cache basé sur l'id du workout
            cache_file = f"cache_workout_{workout_id}.json"
            if os.path.exists(cache_file):
                with open(cache_file, "r", encoding="utf-8") as f: details = json.load(f)
            else:
                details = client.get_activity_exercise_sets(self.activity.get('activityId'))
                # Sauvegarder dans le fichier cache
                with open(cache_file, "w", encoding="utf-8") as f: json.dump(details, f, indent=2)
        else:
            # En production, toujours récupérer depuis l'API
            details = client.get_activity_exercise_sets(self.activity.get('activityId'))

        return details

    def get_garmin_name(self):
        return self.activity.get("activityName", "Unnamed Activity")