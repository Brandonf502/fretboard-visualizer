from .scales import Scales

class Chords:
    def __init__(self):
        self.scales = Scales()
        self.chord = [False, False, False, False, False, False, False, False]
        self.chord_type = None
        self.note = None

        self.chords = {
            "major": [1,3,5],
            "minor": [1,3,5],
            "sus2": [1,2,5],
            "sus4": [1,4,5],
            "augmented": [1,3,5],
            "diminished": [1,3,5],
            "dominant 7": [1,3,5,7],
            "7sus4": [1,4,5,7],
            "minor 7": [1,3,5,7],
            "major 7": [1,3,5,7],
            "half diminished": [1,3,5,7],
            "maj7#5": [1,3,5,7]
        }

    def build_chord(self, note, chord_type):
        self.note = note
        self.chord_type = chord_type

        self.chord = self.chords[chord_type]

        self.build = {
            "major": self.scales.major,
            "minor": self.scales.aeolian,
            "major 7": self.scales.major,
            "minor 7": self.scales.aeolian,
            "dominant 7": self.scales.mixolydian,
            "half diminished": self.scales.locrian,
        }





    def major_chord(self):
        chord = self.chord_type
        note = str(input("Enter a note: "))
        new_chord = []

        filtered_chord, unfiltered_chord = self.scales.major(note)

        for index, interval in enumerate(self.chord):
            if interval:
                chord = list(chord)
                new_chord.append(filtered_chord[index])
        chord = new_chord
        print(chord)
        return chord

    def minor_chord(self):
        chord = self.chord_type
        note = str(input("Enter a note: "))
        new_chord = []

        filtered_chord, unfiltered_chord = self.scales.aeolian(note)

        for index, interval in enumerate(self.chord):
            if interval:
                chord = list(chord)
                new_chord.append(filtered_chord[index])
        chord = new_chord
        print(chord)
        return chord

    def seventh(self):
        chord = self.chord_type
        note = str(input("Enter a note: "))
        new_chord = []

        self.chord[6] = True


        if chord == "major":
            filtered_chord, unfiltered_chord = self.scales.major(note)
        else:
            filtered_chord, unfiltered_chord = self.scales.aeolian(note)

        for index, interval in enumerate(self.chord):
            if interval:
                chord = list(chord)
                new_chord.append(filtered_chord[index])
        chord = new_chord
        print(chord)
        return chord

    def dominant(self):
        chord = self.chord_type
        note = str(input("Enter a note: "))
        new_chord = []

        self.chord[6] = True

        filtered_chord, unfiltered_chord = self.scales.mixolydian(note)

        for index, interval in enumerate(self.chord):
            if interval:
                chord = list(chord)
                new_chord.append(filtered_chord[index])
        chord = new_chord
        print(chord)
        return chord

    def half_diminished(self):
        chord = self.chord_type
        note = str(input("Enter a note: "))
        new_chord = []

        self.chord[6] = True

        filtered_chord, unfiltered_chord = self.scales.locrian(note)

        for index, interval in enumerate(self.chord):
            if interval:
                chord = list(chord)
                new_chord.append(filtered_chord[index])
        chord = new_chord
        print(chord)
        return chord




chord = Chords()

chord.build_chord("A", "augmented")



