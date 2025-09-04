import numpy as np

class Tape:
    def __init__(self, numbers):
        self.tape = numbers
        self.selection_i = 0
        self.selection_j = 0
        self.selection_min = 0
        
    def selection_sort_step(self):
        """
        Returns True if the next step executed, False if the algorithm ended.
        """    
        size = len(self.tape)
        
        if self.selection_i >= size:
            return False
        
        if self.selection_j < size:
            if self.tape[self.selection_j] < self.tape[self.selection_min]:
                self.selection_min = self.selection_j
            self.selection_j += 1
            return True
        
        aux = self.tape[self.selection_i]
        self.tape[self.selection_i] = self.tape[self.selection_min]
        self.tape[self.selection_min] = aux
        
        self.selection_i += 1
        self.selection_min = self.selection_i
        self.selection_j = self.selection_i
        return True
        
    def get_selection_data(self) -> dict[str, int]:
        """
        Collect selection sort indices.

        Returns:
            dict[str, int]: A dictionary with the following keys:
                - "i" (int): The index of the position being swapped.
                - "j" (int): The index of the position being checked for the minimum.
                - "min" (int): The index of the current lowest number found.
                - "array" (list): Current state of the array.
        """
        
        return {
            "i": self.selection_i,
            "j": self.selection_j,
            "min": self.selection_min,
            "array": self.tape
        }
        
    
