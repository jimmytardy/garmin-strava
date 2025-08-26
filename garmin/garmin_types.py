from typing import TypedDict, Optional

class GarminWorkout(TypedDict):
    id: int
    name: str
    type: str
    reps: Optional[int]
    rest: Optional[int]   # temps de repos en secondes
    duration: Optional[int]  # durée totale en secondes
