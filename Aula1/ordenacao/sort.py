from manim import *
from tape import Tape
import sys

class Sort(Scene):
    def draw_title(self, title):
        title = Text(title, font_size=28)
        self.play(
            Write(title),
            run_time= 0.5)
        self.wait(0.5)
        
        self.play(
            title.animate.to_corner(UL),
            run_time = 0.5
        )
        
    def draw_array(self, array):
        

        for number in array:
            box = Square(side_length=self.cell_size)
            number_element = Text(str(number), font_size=36).move_to(box.get_center())
            self.cells.add(VGroup(box, number_element))
        blank_cell = Square(side_length=self.cell_size)
        self.cells.add(VGroup(blank_cell))
        
        self.cells.arrange(RIGHT, buff=0).move_to(ORIGIN)
        
        for cell in self.cells[:-1]:
            self.play(Create(cell[0]), Write(cell[1]), run_time=0.25)
        self.play(Create(self.cells[-1][0]), run_time=0.25)
        
    def draw_marker(self, color, position, distance):
        marker = Triangle(
            fill_color = color,
            fill_opacity = 1,
            stroke_width = 0).scale(0.2)
        
        marker.next_to(self.cells[0][0], position, buff=distance)
        self.add(marker)
        return marker
    
    def move_marker(self, marker, index):
        target_cell = self.cells[index][0]
        target_center = target_cell.get_center()
        current_pos = marker.get_center()
        distance = target_center[0] - current_pos[0]
        
        self.play(
            marker.animate.shift(
                RIGHT * distance),
                run_time = 0.4)
    
    def draw_changed_array(self, data):
        changed = []
        for index, number in enumerate(data["array"]):
                current_number = self.cells[index][1]
                if current_number.text != str(number):
                    new_text = Text(str(number), font_size=36).move_to(self.cells[index][0].get_center())
                    changed.append(Transform(current_number, new_text))
        self.play(*changed, run_time = 1)
        
    def animate_selection(self, array):
        tape = Tape(array)
        
        markers = {}
        markers["i"] = self.draw_marker(YELLOW, UP, 0.2).rotate(PI)
        markers["j"] = self.draw_marker(RED, DOWN, 0.2)
        markers["min"] = self.draw_marker(GREEN, DOWN, 1)
        
        last_i = 0
        while tape.selection_sort_step():
            data = tape.get_selection_data()
            
            if data["i"] != last_i: #i changed
                last_i = data["i"]
                
                self.draw_changed_array(data)
                  
            for key in ["i", "min", "j" ]:
                if key in markers:
                    self.move_marker(markers[key], data[key])
            
    def animate_insertion(self, array):
        pass
            
    def animate_sorting_algorithm(self, algorithm, array):
        if algorithm == 1:
            self.animate_insertion(array)
        elif algorithm == 2:
            self.animate_selection(array)
    
    def construct(self):
        algorithm = int(sys.argv[-1])
        array = [5,2,7,1,3]
        self.cell_size = 1.0
        self.cells = VGroup()
        
        title = "Inserção" if algorithm == 1 else "Seleção"
        self.draw_title(f"Ordenação por {title}")
        
        self.draw_array(array)
        self.animate_sorting_algorithm(algorithm, array)

        self.wait(2)