class Tape:
    def __init__(self, numbers):
        self.tape = numbers
        self.selection_i = 0
        self.selection_j = 0
        self.selection_min = 0
        self.step = 0  # keeps track of the pseudocode line
        
    def selection_sort_step(self):
        size = len(self.tape)
        if self.selection_i >= size:
            return False
        
        # Searching for the minimum
        if self.selection_j < size:
            if self.tape[self.selection_j] < self.tape[self.selection_min]:
                self.selection_min = self.selection_j
            self.selection_j += 1
            self.step = 3  # searching for min
            return True
        
        # Swap the minimum with the current i
        aux = self.tape[self.selection_i]
        self.tape[self.selection_i] = self.tape[self.selection_min]
        self.tape[self.selection_min] = aux
        
        self.selection_i += 1
        self.selection_min = self.selection_i
        self.selection_j = self.selection_i
        self.step = 4  # swap done
        return True
    
    def get_selection_data(self):
        return {
            "i": self.selection_i,
            "j": self.selection_j,
            "min": self.selection_min,
            "array": self.tape,
            "line": self.step
        }
    
