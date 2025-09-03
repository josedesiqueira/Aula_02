from manim import *
import sys
from tape import Tape
from insertion import animate_insertion
from selection import animate_selection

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
        
    def draw_array(self):
        cell_size = 1.0

        for number in self.array.get_numbers():
            box = Square(side_length=cell_size)
            number_element = Text(str(number), font_size=36).move_to(box.get_center())
            self.cells.add(VGroup(box, number_element))
        blank_cell = Square(side_length=cell_size)
        self.cells.add(VGroup(blank_cell))
        
        self.cells.arrange(RIGHT, buff=0).move_to(ORIGIN)
        
        for cell in self.cells[:-1]:
            self.play(Create(cell[0]), Write(cell[1]), run_time=0.25)
        self.play(Create(self.cells[-1][0]), run_time=0.25)
        
    def animate_sorting_algorithm(self, algorithm):
        if algorithm == 1:
            animate_insertion(self.array, self.cells)
        elif algorithm == 2:
            animate_selection(self.array, self.cells)
    
    def construct(self):
        algorithm = int(sys.argv[-1])
        self.array = Tape([1,2,3,4,5])
        self.cells = VGroup()
        self.draw_title("Ordenação por Inserção")
        self.draw_array()
        self.animate_sorting_algorithm(algorithm)

        self.wait(2)