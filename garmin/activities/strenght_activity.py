import math

from garmin.activities.base_activity import GarminBaseActivity


class GarminStrenghtActivity(GarminBaseActivity):
    activity_id = "strength_training"

    def get_garmin_description(self) -> str:
        """
        Génère une description lisible pour Strava à partir des exerciseSets Garmin.
        Utilise _category_map pour renommer les catégories et _get_exercices pour récupérer les séries.
        """
        exercices_data = self._get_exercices()
        if not exercices_data:
            return ""

        series_brutes = exercices_data.get("exerciseSets", [])
        lignes = []
        series_grouped = []

        for index, serie_brute in enumerate(series_brutes):
            if serie_brute.get('setType') == 'REST' or index == 0: #repos ou echauffement
                continue
            category_item = serie_brute.get('exercises')[0] if serie_brute.get('exercises') else {}
            serie_category = category_item.get('name') if category_item.get('name') else category_item.get('category', 'UNKNOWN')
            repetitionCount = serie_brute.get('repetitionCount')
            duration = serie_brute.get('duration', 0)
            rep_value = repetitionCount if repetitionCount else math.ceil(duration)
            if series_grouped and series_grouped[-1]['category'] == serie_category:
                series_grouped[-1]['reps'].append(rep_value)
            else:
                unite = 's' if not repetitionCount else ''
                series_grouped.append({
                    'category': serie_category,
                    'reps': [rep_value],
                    'unite': unite
                })
        # on supprime le dernier élement si c'est UNKNOWN
        if series_grouped[-1].get('category') == 'UNKNOWN':
            series_grouped = series_grouped[:-1]
        # Construire les lignes lisibles
        for serie in series_grouped:
            nom_exercice = self._category_map(serie.get('category'))
            reps = serie.get('reps', [])
            unite = serie.get('unite', '')
            ligne = f"{nom_exercice}: "
            if reps and all(r == reps[0] for r in reps):
                # Toutes les reps identiques
                ligne += f"{len(reps)}x{reps[0]}{unite}"
            else:
                # Affichage normal
                ligne += '-'.join([str(r) + unite for r in reps])
            lignes.append(ligne)

        return "\n".join(lignes)

    def _category_map(self, category):
        return  {
            "L_SIT": "L-Sit",
            "_90_DEGREE_STATIC_HOLD": "Handstand",
            "PUSH_UP": "Pompes",
            "PULL_UP": "Tractions",
            "INCLINE_DIP": "Dips",
            "CARDIO": "Echauffement",
            "CORE": "Core",
            "TRICEPS_EXTENSION": "Triceps Extension",
            "PLANK": "Planche",
            "PIKE_PUSH_UP": "Pompes Pike",
        }.get(category, category)