import json
from pathlib import Path


class SaveManager:
    def __init__(self):
        self.file = Path(__file__).resolve().parents[1] / "guitars.json"
        try:
            self.guitars = json.loads(self.file.read_text())
        except FileNotFoundError:
            self.guitars = []


    def search_guitar(self, name):
        for saved_guitar in self.guitars:
            if saved_guitar['name'] == name:
                return True
        return False

    def save_guitar(self, name, tuning, frets):
        guitar = {
            "name": name,
            "tuning": tuning,
            "frets": frets
        }
        found = self.search_guitar(name)
        if found:
            error = f"A guitar with the name {name} already exists."
            raise ValueError(error)
        else:
            self.guitars.append(guitar)

        with open(self.file, 'w') as file:
            json.dump(self.guitars, file, indent=4)


    def load_guitar(self, name):
        for loaded_guitar in self.guitars:
            if loaded_guitar['name'] == name:
                tuning = loaded_guitar['tuning']
                frets = loaded_guitar['frets']
                return tuning, frets

        return None



