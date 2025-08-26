import json
import os
import traceback
from datetime import datetime
from dotenv import load_dotenv
from garminconnect import Garmin, GarminConnectTooManyRequestsError, GarminConnectConnectionError

from garmin.activities.strenght_activity import GarminStrenghtActivity

username = os.getenv("GARMIN_USERNAME")
password = os.getenv("GARMIN_PASSWORD")


# Charger les identifiants depuis .env
load_dotenv()

# Date de début pour filtrer les activités
DATE_START = datetime(2025, 8, 10)
CACHE_FILE = "cached_workouts.json"
def get_cached_workouts():
    # Si le fichier cache existe, le lire
    if os.path.exists(CACHE_FILE):
        print(f"📂 Utilisation du cache : {CACHE_FILE}")
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            workouts = json.load(f)
    else:
        print("🔄 Récupération des workouts depuis Garmin...")
        # Initialisation du client Garmin
        try:
            client = Garmin(username, password)
            client.login()
        except (GarminConnectConnectionError, GarminConnectTooManyRequestsError) as err:
            print(f"Erreur de connexion Garmin : {err}")
            client = None
        workouts = client.get_activities()  # ou get_workouts() si tu veux tous les trainings
        # Écrire la réponse dans le fichier
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(workouts, f, indent=2)
        print(f"✅ Workouts sauvegardés dans {CACHE_FILE}")
    return workouts

def main():
    try:
        # Récupérer tous les entraînements créés sur Garmin Connect
        workouts = get_cached_workouts()
        if not workouts:
            print("❌ Aucun entraînement trouvé")
            return
        # Filtrer les entraînements depuis le 1er août
        recent_trainings = [
            w for w in workouts
            if datetime.strptime(w.get('startTimeLocal'), "%Y-%m-%d %H:%M:%S") >= DATE_START
        ]
        # print([w for w in recent_trainings if w.get('activityType', {}).get('typeKey') == 'strength_training'])
        # print(json.dumps([{'id': w.get('activityId'), 'name': w.get('activityName'), **w} for w in recent_trainings], indent=2))

        for w in recent_trainings:
            if w.get('activityType', {}).get('typeKey') == 'strength_training':
                print('============================')
                print(GarminStrenghtActivity(w).get_garmin_name())
                print(GarminStrenghtActivity(w).get_garmin_description())
        print(f"✅ {len(recent_trainings)} entraînements depuis le 1er août :\n")

        # for w in recent_trainings:
        #     workout_id = w["workoutId"]
        #     details = get_workout_details(workout_id)
        #     if details:
        #         print(f"- {details['name']} | Type: {details['type']} | "
        #               f"Reps: {details['reps']} | Rest: {details['rest']} | "
        #               f"Duration: {details['duration']}s")
        #     else:
        #         print(f"- {w.get('name', 'Unknown')} | Détails non récupérés")

    except Exception as e:
        traceback.print_exc()

if __name__ == "__main__":
    main()
