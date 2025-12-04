from manim import *
from tape import Tape
from utils import *

class SelecitonSortScene(Scene):
    def construct(self):
        array = [5, 2, 7, 1, 3]
        self.cell_size = 1.0
        
        code_lines = [
            "Cria ms na esquerda do 1º número",            # 0
            "Enquanto houver número à direita de ms:",     # 1
            "\tCria mi em ms",                             # 2
            "\tProcurar menor à direita de mi",            # 3
            "\tTrocar menor com número à direita de ms",   # 4
            "\tAvançar ms"                                 # 5
        ]
        setup_scene(self, array, "Seleção", code_lines)
        self.persistent_lines = set()

        tape = Tape(array)
        markers = {}
        marker_positions = {}
        underline = None
        max_index = len(array) - 1

        highlight_line(self, self.code, 0)
        markers["ms"] = draw_marker(self, self.cells[0][0], "UP", "LEFT", create_run_time=0.6)
        marker_positions["ms"] = 0
        
        self.persistent_lines.add(1)
        
        highlight_line(self, self.code, 2)
        markers["mi"] = draw_marker(self, self.cells[0][0], "DOWN", "RIGHT", create_run_time=0.4)
        marker_positions["mi"] = 0

        last_min = 0
        target_number = self.cells[last_min][1]
        underline = Line(
            start=target_number.get_bottom() + LEFT * 0.25,
            end=target_number.get_bottom() + RIGHT * 0.25,
            color=GREEN
        ).shift(DOWN * 0.05)
        self.play(Create(underline), run_time=0.25)

        while tape.selection_sort_step():
            data = tape.get_selection_data()
            i_idx = max(0, min(data["i"], max_index))
            j_idx = min(data["j"], max_index)
            min_idx = max(0, min(data["min"], max_index))

            if data["line"] == 4:
                highlight_line(self, self.code, 4)
                draw_changed_array(self, data, run_time=0.6)
                if underline:
                    self.remove(underline)
                    underline = None
                highlight_line(self, self.code, 5)

            if marker_positions["ms"] != i_idx:
                move_marker(self, markers["ms"], marker_positions["ms"], i_idx, run_time=0.25)
                marker_positions["ms"] = i_idx
                highlight_line(self, self.code, 2)

                last_min = i_idx
                target_number = self.cells[last_min][1]
                underline = Line(
                    start=target_number.get_bottom() + LEFT * 0.25,
                    end=target_number.get_bottom() + RIGHT * 0.25,
                    color=GREEN
                ).shift(DOWN * 0.05)
                self.play(Create(underline), run_time=0.25)

                move_marker(self, markers["mi"], marker_positions["mi"], i_idx, run_time=0.25)
                marker_positions["mi"] = i_idx

            if data["line"] == 3 and j_idx >= i_idx:
                highlight_line(self, self.code, 3)
                if marker_positions["mi"] != j_idx:
                    move_marker(self, markers["mi"], marker_positions["mi"], j_idx, run_time=0.25)
                    marker_positions["mi"] = j_idx

                x = data["array"][j_idx]
                y = data["array"][last_min]
                show_comparison(self, x, y, "<", stay_time=0.9)

                if x < y:
                    last_min = j_idx
                    if underline:
                        self.remove(underline)
                    target_number = self.cells[last_min][1]
                    underline = Line(
                        start=target_number.get_bottom() + LEFT * 0.25,
                        end=target_number.get_bottom() + RIGHT * 0.25,
                        color=GREEN
                    ).shift(DOWN * 0.05)
                    self.play(Create(underline), run_time=0.28)

        finalize_scene(self)