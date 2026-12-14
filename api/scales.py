from fastapi import APIRouter
from core.scales import Scales

router = APIRouter()

@router.get("/scales/{mode}/{root}")
def get_scale(mode:str, root:str):
    note = root.upper()
    mode = mode.lower()
    filtered = make_scale(mode, note)
    return {mode: {note: filtered}}

def make_scale(mode:str,root:str):
    scale = Scales()
    modes = {
        "major" : scale.major,
        "minor" : scale.aeolian,
        "dorian": scale.dorian,
        "phrygian" : scale.phrygian,
        "lydian" : scale.lydian,
        "mixolydian" : scale.mixolydian,
        "locrian" : scale.locrian,
    }
    selected_method = modes[mode]
    filtered, unfiltered = selected_method(root)

    return filtered