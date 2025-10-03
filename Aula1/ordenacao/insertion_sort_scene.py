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
            "\tEnquanto tem nº à esquerda de mi:",
            "\t\tSe nº à esquerda de mi>direita:",        
            "\t\t\tTroque os números de lugar",                             
            "\t\tVolte mi uma posição",                                     
            "\tAvance ms"   
        ]

        code = setup_scene(self, numbers, "Inserção", code_lines)
        self.persistent_lines = set()

        markers = {}
        marker_positions = {}
        highlight_line(self, code, 0)
        markers["ms"] = draw_marker(self, self.cells[0][0], position="UP", side="RIGHT")
        self.persistent_lines.add(1)
        
        highlight_line(self, code, 2)
        markers["mi"] = draw_marker(self, self.cells[0][0], position="DOWN", side="RIGHT")
        marker_positions["ms"] = 0
        marker_positions["mi"] = 0

        while tape.insertion_sort_step():
            data = tape.get_insertion_data()
            
            if data["line"] == 4 or data["line"] == 5 or data["line"] == 6:
                self.persistent_lines.add(3)
            else:
                self.persistent_lines.remove(3)
            if data["line"] != 7:
                highlight_line(self, code, data["line"])

            if data["line"] == 4:
                j = data["j"]
                show_comparison(self, int(self.cells[j][1].get_text()), int(self.cells[j+1][1].get_text()), op=">")
                
            if int(self.cells[j][1].get_text()) > int(self.cells[j+1][1].get_text()) and data["line"] == 7:
                highlight_line(self, code, 5)
                
            draw_changed_array(self, data, run_time=0.4)

            if data["line"] == 7:
                highlight_line(self, code, 7)
            move_marker(self, markers["ms"], marker_positions["ms"], data["i"])
            if data["line"] == 5:
                highlight_line(self, code, 6)
            move_marker(self, markers["mi"], marker_positions["mi"], data["j"])
            marker_positions["ms"] = data["i"]
            marker_positions["mi"] = data["j"]

        finalize_scene(self)