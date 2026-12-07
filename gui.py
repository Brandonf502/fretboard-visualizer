import tkinter as tk
from guitar import Guitar
from scales import Scales
from save import SaveManager
from tkinter import simpledialog

class GuitarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Guitar Fretboard Visualizer")
        self.root.geometry("1200x500")

        self.controls = tk.Frame(self.root)

        self.tuning_controls = tk.Frame(self.root)
        self.selected_root = tk.StringVar()
        self.selected_root.set("C")
        self.selected_mode = tk.StringVar()
        self.selected_mode.set("All")
        self.selected_guitar = tk.StringVar()
        self.selected_guitar.set("Standard")
        self.string_count = tk.IntVar()
        self.string_count.set(6)
        self.fret_count = tk.IntVar()
        self.fret_count.set(22)
        self.tuning_vars = []

        self.guitar = None
        self.name = None
        self.guitar_menu = None
        self.saved_guitars = []
        self.music = Scales()
        self.user = SaveManager()




        self.controls.pack(fill="x")
        self.tuning_controls.pack(fill="x")

        self.build_controls()
        self.tuning_settings()
        self.build_canvas()

    def build_canvas(self):
        self.canvas = tk.Canvas(
            self.root,
            width=1100,
            height=350,
            background="black",
        )
        self.canvas.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20,
        )
        self.canvas.bind("<Configure>", self.draw_fretboard)

    def build_controls(self,):
        self.load_guitars()
        root_label = tk.Label(
            self.controls,
            text="Root:"
        )
        mode_label = tk.Label(
            self.controls,
            text="Mode:"
        )
        string_count_label = tk.Label(
            self.controls,
            text="String Count:"
        )
        fret_count_label = tk.Label(
            self.controls,
            text="Fret Count:"
        )
        selected_guitar_label = tk.Label(
            self.controls,
            text="Selected Guitar:"
        )
        apply_button = tk.Button(
            self.controls,
            text="Apply",
            command=self.create_guitar
        )
        save_button = tk.Button(
            self.controls,
            text="Save",
            command=self.save_fretboard,
        )

        load_button = tk.Button(
            self.controls,
            text="Load",
            command=self.load_fretboard,
        )

        root_menu = tk.OptionMenu(
            self.controls,
            self.selected_root,
            *self.music.notes,
            command=self.update_scale
        )

        mode_menu = tk.OptionMenu(
            self.controls,
            self.selected_mode,
            "All",
            *self.music.modes,
            command=self.update_scale
        )

        self.guitar_menu = tk.OptionMenu(
            self.controls,
            self.selected_guitar,
            *self.saved_guitars,
            command=lambda choice:self.load_fretboard
        )

        string_count_menu = tk.Spinbox(
            self.controls,
            from_=1,
            to=12,
            textvariable = self.string_count,
            command=self.tuning_settings
        )

        fret_count_menu = tk.Spinbox(
            self.controls,
            from_=5,
            to=36,
            textvariable = self.fret_count
        )


        root_label.pack(side="left")
        root_menu.pack(side="left")

        mode_label.pack(side="left")
        mode_menu.pack(side="left")

        string_count_label.pack(side="left")
        string_count_menu.pack(side="left")

        fret_count_label.pack(side="left")
        fret_count_menu.pack(side="left")
        save_button.pack(side="right")
        load_button.pack(side="right")
        self.guitar_menu.pack(side="right")
        selected_guitar_label.pack(side="right")


        apply_button.pack(side="left")


    def tuning_settings(self):
        string_count = self.string_count.get()
        for widget in self.tuning_controls.winfo_children():
            widget.destroy()
        self.tuning_vars = []
        notes = ['E', 'A', 'D', 'G', 'B', 'E']
        for i in range(string_count):
            tuning_var = tk.StringVar()
            if i < len(notes):
                tuning_var.set(f"{notes[i]}")
            else:
                tuning_var.set("")

            self.tuning_vars.append(tuning_var)
            tuning_menu = tk.OptionMenu(
                self.tuning_controls,
                tuning_var,
                *self.music.notes
            )
            tuning_menu_label = tk.Label(
                self.tuning_controls,
                text=f"String {i + 1} Tuning:"
            )
            tuning_menu_label.pack(side="left")
            tuning_menu.pack(side="left")

    def get_selected_scale(self):
        note = self.selected_root.get()
        mode = self.selected_mode.get()

        mode_functions = {
            "major": self.music.major,
            "dorian": self.music.dorian,
            "phrygian": self.music.phrygian,
            "lydian": self.music.lydian,
            "mixolydian": self.music.mixolydian,
            "aeolian": self.music.aeolian,
            "locrian": self.music.locrian
        }

        play = mode_functions[mode]

        return play(note)

    def draw_fretboard(self, event=None):
        if not self.guitar:
            self.guitar = Guitar(22, ["E", "A", "D", "G", "B", "E"])
            self.guitar.play()

        self.canvas.delete("all")

        string_count = self.guitar.string_count
        fret_count = self.guitar.frets
        tuning = self.guitar.tuning
        string_width = 3.5

        margin = 50
        canvas_height = self.canvas.winfo_height()
        canvas_width = self.canvas.winfo_width()
        usable_width = canvas_width - (margin * 2)
        fretboard_width = usable_width

        fretboard_height = 250
        string_padding = 15
        string_spacing = (fretboard_height - 2 * string_padding) / (string_count - 1)
        scale_length = fretboard_width / (1 - 2 ** (-fret_count / 12))
        fretboard_top = (canvas_height - fretboard_height) / 2
        fretboard_bottom = fretboard_top + fretboard_height

        x1 = margin
        x2 = usable_width + margin

        self.canvas.create_rectangle(
            x1,
            fretboard_top,
            x2,
            fretboard_bottom,
            fill="#2b2118",
            outline=""
        )

        self.canvas.create_line(margin, fretboard_top, margin, fretboard_bottom, fill="silver", width=6)

        self.draw_inlays(fret_count, scale_length, margin, fretboard_top, fretboard_height)

        for i in range(1, fret_count + 1):
            x = margin + scale_length * (1 - 2 ** (-i / 12))
            self.canvas.create_line(x, fretboard_top, x, fretboard_bottom, fill="silver")

        for i in range(string_count):
            display_string = (string_count -1) - i


            y = (fretboard_top + string_padding) + (string_spacing * display_string)
            self.canvas.create_line(x1, y, x2, y, fill="grey", width=string_width)
            self.canvas.create_text(x1 - 10, y, text=tuning[i], fill="white")
            string_width -= 0.5

        self.draw_notes(
            string_count,
            fret_count,
            margin,
            fretboard_top,
            string_spacing,
            scale_length,
            string_padding

        )

    def draw_notes(
            self,
            string_count,
            fret_count,
            margin,
            fretboard_top,
            string_spacing,
            scale_length,
            string_padding

    ):
        selected_mode = self.selected_mode.get()
        if selected_mode == "All":
            fretboard_scale = self.music.notes
        else:
            display_scale,fretboard_scale = self.get_selected_scale()

        radius = 10

        for i in range(string_count):
            string_key = f"String {i + 1}"
            display_string = (string_count -1) - i


            # Y position stays the same for every note
            # on this particular string.
            note_y = (fretboard_top + string_padding) + (string_spacing * display_string)

            # Go through frets 1 through 22
            for j in range(1, fret_count + 1):
                # Find the center of this fret space.
                left_fret = scale_length * (1 - 2 ** (-(j - 1) / 12))
                right_fret = scale_length * (1 - 2 ** (-j / 12))
                fret_width = right_fret - left_fret
                diameter = fret_width * 0.7
                radius = diameter / 2
                if radius >= 10:
                    radius = 10
                note_x = (margin + (left_fret + right_fret) / 2)

                # Get the actual note from your fretboard dictionary.
                note = self.guitar.fretboard[string_key][j]

                if note in fretboard_scale:

                    # Draw the note bubble.
                    self.canvas.create_oval(
                        note_x - radius,
                        note_y - radius,
                        note_x + radius,
                        note_y + radius,
                        fill="white"
                    )

                    self.canvas.create_text(
                        note_x,
                        note_y,
                        text=note,
                        fill="black"
                    )

    def draw_inlays(self, fret_count, scale_length, margin, fretboard_top, fretboard_height):
        inlay_frets = [3,5,7,9,12,15,17,19,21,24]
        radius = 6
        for fret in inlay_frets:
            if fret <= fret_count:
                left_fret = scale_length * (1 - 2 ** (-(fret - 1) / 12))
                right_fret = scale_length * (1 - 2 ** (-fret / 12))
                fret_midpoint = margin + (left_fret + right_fret) / 2
                inlay_y = fretboard_top + fretboard_height / 2
                inlay_x = fret_midpoint
                if fret != 12 and fret != 24:
                    self.canvas.create_oval(
                        inlay_x - radius,
                        inlay_y - radius,
                        inlay_x + radius,
                        inlay_y + radius,
                        fill="dark grey"
                    )
                elif fret == 12 or fret == 24:
                    upper_inlay_y = fretboard_top + fretboard_height / 3
                    lower_inlay_y = fretboard_top + fretboard_height * (2 / 3)
                    self.canvas.create_oval(
                        inlay_x - radius,
                        upper_inlay_y - radius,
                        inlay_x + radius,
                        upper_inlay_y + radius,
                        fill="dark grey"
                    )
                    self.canvas.create_oval(
                        inlay_x - radius,
                        lower_inlay_y - radius,
                        inlay_x + radius,
                        lower_inlay_y + radius,
                        fill="dark grey"
                    )
                else:
                    continue


    def create_guitar(self):
        fret_count = self.fret_count.get()
        tuning = []

        for string in self.tuning_vars:
            tuning.append(string.get())

        self.guitar = Guitar(fret_count, tuning)
        self.guitar.play()
        self.draw_fretboard()
        return self.guitar

    def update_scale(self, selection):
        self.draw_fretboard()

    def save_fretboard(self):
        self.name = simpledialog.askstring("Guitar Name: ", "Enter Guitar Name")
        if self.name == "":
            self.name = ", ".join(self.guitar.tuning)
        if self.name is None:
            return
        self.user.save_guitar(self.name, self.guitar.tuning, self.guitar.frets)
        self.load_guitars()
        self.update_guitars()


    def load_guitars(self):
        self.saved_guitars = []
        for loaded_guitar in self.user.guitars:
            name = loaded_guitar['name']
            self.saved_guitars.append(name)
        return self.saved_guitars

    def load_fretboard(self):
        try:
            tuning, frets = self.user.load_guitar(self.selected_guitar.get())
            self.guitar = Guitar(frets, tuning)
            self.guitar.play()
            self.draw_fretboard()
            for note in tuning:
                self.tuning_vars[tuning.index(note)].set(note)

            if self.selected_guitar.get() == "Standard":
                self.selected_guitar.set("Standard")
                self.guitar = Guitar(22, ["E", "A", "D", "G", "B", "E"])
                self.guitar.play()
                self.draw_fretboard()


        except TypeError:
            return None

    def update_guitars(self):
        self.guitar_menu["menu"].delete(0, "end")
        for guitar in self.saved_guitars:
            self.guitar_menu["menu"].add_command(
                label=guitar, command=lambda value=guitar: self.selected_guitar.set(value)
            )


def main():
    root = tk.Tk()
    app = GuitarApp(root)
    root.mainloop()



if __name__ == "__main__":
    main()








