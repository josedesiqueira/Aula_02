from manim import *
from utils import *
from tape import Tape


class InsertionSortScene(Scene):
    def construct(self):
        # Initial data
        numbers = [5, 2, 4, 6, 1, 3]
        self.cell_size = 1.0
        tape = Tape(numbers)

        code_lines = [
            "Coloque uma ms à direita do primeiro número",
            "Enquanto houver número à direita da ms:",
            "\tCrie mi em ms",
            "\tEnquanto há nº à esquerda de mi:",
            "\t\tSe nº à esquerda de mi>direita:",        
            "\t\t\tTroque os números de lugar",                             
            "\t\tVolte mi uma posição",                                     
            "\tAvance ms"   
        ]

        # Setup
        code = setup_scene(self, numbers, "Inserção", code_lines)
        self.persistent_lines = set()

        # Draw markers
        markers = {}
        marker_positions = {}
        highlight_line(self, code, 0)
        markers["ms"] = draw_marker(self, self.cells[0][0], position="UP", side="RIGHT")
        self.persistent_lines.add(1)
        
        highlight_line(self, code, 2)
        markers["mi"] = draw_marker(self, self.cells[0][0], position="DOWN", side="RIGHT")
        marker_positions["ms"] = 0
        marker_positions["mi"] = 0

        # Sorting loop
        while tape.insertion_sort_step():
            data = tape.get_insertion_data()
            
            if data["line"] == 4 or data["line"] == 5:
                self.persistent_lines.add(3)
            else:
                self.persistent_lines.remove(3)
            
            # Highlight the current line
            highlight_line(self, code, data["line"])

            # If comparing, show comparison animation
            if data["line"] == 4:
                j = data["j"]
                show_comparison(self, int(self.cells[j][1].get_text()), int(self.cells[j+1][1].get_text()), op=">")
                


            # Update array to match tape state
            draw_changed_array(self, data, run_time=0.4)

            # Move markers
            move_marker(self, markers["ms"], marker_positions["ms"], data["i"])
            move_marker(self, markers["mi"], marker_positions["mi"], data["j"])
            marker_positions["ms"] = data["i"]
            marker_positions["mi"] = data["j"]

        # Finalize scene
        finalize_scene(self)