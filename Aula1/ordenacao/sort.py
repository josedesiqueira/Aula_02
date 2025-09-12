from manim import *
from tape import Tape
import sys

class Sort(Scene):
    def draw_title(self, title):
        title = Text(title, font_size=28)
        self.play(Write(title), run_time=0.5)
        self.wait(0.5)
        self.play(title.animate.to_corner(UL), run_time=0.5)
        
    def draw_array(self, array):
        blank_cell = Square(side_length=self.cell_size)
        self.cells.add(VGroup(blank_cell))  # index 0 = blank
        for number in array:
            box = Square(side_length=self.cell_size)
            number_element = Text(str(number), font_size=36).move_to(box.get_center())
            self.cells.add(VGroup(box, number_element))
        
        self.cells.arrange(RIGHT, buff=0).move_to(ORIGIN)
        
        for cell in self.cells:
            if len(cell) == 2:
                self.play(Create(cell[0]), Write(cell[1]), run_time=0.25)
            else:
                self.play(Create(cell[0]), run_time=0.25)
        
    def draw_marker(self, target_cell, position="UP", side="LEFT"):
        marker = Text("'", color=WHITE).scale(2)
        vertical = 1 if position == "UP" else -1
        horizontal = -1 if side == "LEFT" else 1
        pos = [
            target_cell.get_x() + horizontal * (self.cell_size / 2) - 0.2 * horizontal,
            target_cell.get_y() + vertical * (self.cell_size / 2),
            0,
        ]
        marker.move_to(pos)
        self.add(marker)
        return marker
    
    def move_marker(self, marker, index):
        current_cell = round((marker.get_x() - self.cells[1][0].get_x()) / self.cell_size) + 1
        distance = index - current_cell
        self.play(marker.animate.shift(RIGHT * distance), run_time=0.4)
    
    def draw_changed_array(self, data):
        changed = []
        for index, number in enumerate(data["array"], start=1):  # offset by 1
            current_number = self.cells[index][1]
            if current_number.text != str(number):
                new_text = Text(str(number), font_size=36).move_to(self.cells[index][0].get_center())
                changed.append(Transform(current_number, new_text))
        if changed:
            self.play(*changed, run_time=1)
        
    def animate_selection(self, array):
        tape = Tape(array)
        markers = {}
        markers["i"] = self.draw_marker(self.cells[1][0], "UP", "LEFT").rotate(PI)
        markers["j"] = self.draw_marker(self.cells[1][0], "DOWN", "RIGHT")
        underline = None
        last_i = 1
        last_min = None
        max_index = len(array)  # last number cell index

        while tape.selection_sort_step():
            data = tape.get_selection_data()
            i_idx = min(data["i"] + 1, max_index)
            j_idx = min(data["j"] + 1, max_index)
            min_idx = min(data["min"] + 1, max_index)
            
            if i_idx != last_i:
                last_i = i_idx
                self.draw_changed_array(data)
                
            if min_idx != last_min and min_idx <= max_index:
                target_number = self.cells[min_idx][1]
                new_underline = Line(
                    start=target_number.get_bottom() + LEFT * 0.3,
                    end=target_number.get_bottom() + RIGHT * 0.3,
                    color=GREEN
                ).shift(DOWN * 0.05)
                if underline:
                    self.remove(underline)
                self.play(Create(new_underline), run_time=0.3)
                underline = new_underline
                last_min = min_idx
                  
            self.move_marker(markers["i"], i_idx)
            self.move_marker(markers["j"], j_idx)
            
    def animate_insertion(self, array):
        pass
            
    def animate_sorting_algorithm(self, algorithm, array):
        if algorithm == 1:
            self.animate_insertion(array)
        elif algorithm == 2:
            self.animate_selection(array)
    
    def construct(self):
        algorithm = int(sys.argv[-1])
        array = [5, 2, 7, 1, 3]
        self.cell_size = 1.0
        self.cells = VGroup()
        title = "Inserção" if algorithm == 1 else "Seleção"
        self.draw_title(f"Ordenação por {title}")
        self.draw_array(array)
        self.animate_sorting_algorithm(algorithm, array)
        self.wait(2)
