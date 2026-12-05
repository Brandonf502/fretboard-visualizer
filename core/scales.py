class Scales:
    '''
    There are 7 total modes in western music. These modes are all derived from the major scale.
    Major scale is our home mode and most common.
    If we're working from the A major scale. A, B, C#, D, E, F#, G#, A. to get the dorian mode of this major scale we will start from the second interval.
    A, B, C#, D, E, F#, G#, A        Notice in th example to the left, each mode uses the exact same notes as the parent major scale. Everything in music works like a circle.
    B, C#, D, E, F#, G#, A, B
    C#, D, E, F#, G#, A, B, C#
    D, E, F#, G#, A, B, C#, D
    E, F#, G#, A, B, C#, D, E
    F#, G#, A, B, C#, D, E, F#
    G#, A, B, C#, D, E, F#, G#
    '''
    def __init__(self):
        self.notes = ['A', 'A#', 'B', 'C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#']
        self.modes = ['major', 'dorian', 'phrygian', 'lydian', 'mixolydian', 'aeolian', 'locrian', 'augmented']
        self.major_mode = []
        self.melodic_minor_mode = None
        self.dorian_mode = []
        self.phrygian_mode = []
        self.lydian_mode = []
        self.mixolydian_mode = []
        self.aeolian_mode = []
        self.locrian_mode = []
        self.augmented_mode = []

    def whole_step(self, note): ## Define what a whole step is in music theory ##
        if note in self.notes:
            index = self.notes.index(note)
            index = (index + 2) % len(self.notes)
            return self.notes[index]
        return note

    def half_step(self, note):## define a half step in music theory ##
        if note in self.notes:
            index = self.notes.index(note)
            index = (index + 1) % len(self.notes)
            return self.notes[index]
        return note

    def filter(self, note):
        letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
        index = letters.index(note[0])
        scale = []
        for i in range(8):
            scale.append(letters[index])
            index += 1
            if index == len(letters):
                index = 0
        return scale

    def filter_scale(self, note, scale):
        tet = self.notes
        proper_scale = scale
        filtered_scale = self.filter(note)
        new_scale = []
        for generated, filtered in zip(proper_scale, filtered_scale):
            if generated == filtered:
                new_scale.append(filtered)
            else:
                if generated in tet and filtered in tet:
                    k = tet.index(generated)
                    l = tet.index(filtered)
                    distance = (k - l + 6) % 12 - 6
                    whole_step_up = distance == 2
                    whole_step_down = distance == -2
                    half_step_up = distance == 1
                    half_step_down = distance == -1
                    if whole_step_up:
                        new_scale.append(filtered + '##')
                    elif whole_step_down:
                        new_scale.append(filtered + 'bb')
                    elif half_step_up:
                        new_scale.append(filtered + '#')
                    elif half_step_down:
                        new_scale.append(filtered + 'b')
        return new_scale

    def major(self, note):
        '''
        Scales are built off of whole steps and half steps. Using the chromatic scale starting from your desired note.
        W W H W W W H builds a major scale. now just like the modes. Move to the subsequent interval to get dorian etc.
        W H W W W H W is the formula to build a Dorian scale..so on so forth.
        '''
        scale = []
        if note in self.notes:
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)

            self.major_mode = self.filter_scale(scale[0], scale)
        return self.major_mode, scale

    def dorian(self, note):
        scale = []
        if note in self.notes:
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)

            self.dorian_mode = self.filter_scale(scale[0], scale)
        return self.dorian_mode, scale

    def phrygian(self, note):
        scale = []
        if note in self.notes:
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)

            self.phrygian_mode = self.filter_scale(scale[0], scale)
        return self.phrygian_mode, scale

    def lydian(self, note):
        scale = []
        if note in self.notes:
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)

            self.lydian_mode = self.filter_scale(scale[0], scale)
        return self.lydian_mode, scale

    def mixolydian(self, note):
        scale = []
        if note in self.notes:
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)

            self.mixolydian_mode = self.filter_scale(scale[0], scale)
        return self.mixolydian_mode, scale

    def aeolian(self, note):
        scale = []
        if note in self.notes:
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)

            self.aeolian_mode = self.filter_scale(scale[0], scale)
        return self.aeolian_mode, scale

    def locrian(self, note):
        scale = []
        if note in self.notes:
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)
            note = self.whole_step(note)
            scale.append(note)

            self.locrian_mode = self.filter_scale(scale[0], scale)
        return self.locrian_mode, scale

    def augmented(self, note):
        scale = []
        tet = self.notes
        root = note
        if note in self.notes:
            scale.append(note)
            note = self.whole_step(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.half_step(note)
            scale.append(note)
            note = self.whole_step(note)
            note = self.half_step(note)
            scale.append(note)

            letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
            index = letters.index(root[0])
            proper_scale = []
            for i in range(6):
                proper_scale.append(letters[index])
                index += 1
                if index == len(letters):
                    index = 0

            new_scale = []
            for generated, filtered in zip(scale, proper_scale):
                if generated == filtered:
                    new_scale.append(filtered)
                else:
                    if generated in tet and filtered in tet:
                        k = tet.index(generated)
                        l = tet.index(filtered)
                        distance = (k - l + 6) % 12 - 6
                        whole_step_up = distance == 2
                        whole_step_down = distance == -2
                        half_step_up = distance == 1
                        half_step_down = distance == -1
                        if whole_step_up:
                            new_scale.append(filtered + '##')
                        elif whole_step_down:
                            new_scale.append(filtered + 'bb')
                        elif half_step_up:
                            new_scale.append(filtered + '#')
                        elif half_step_down:
                            new_scale.append(filtered + 'b')

            self.augmented_mode = new_scale


        return self.augmented_mode, scale


scale = Scales()

b = scale.augmented('G')
print(b)

















