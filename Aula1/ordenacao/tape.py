import numpy as np

class Tape:
    def __init__(self, numbers):
        self.tape = np.array(numbers)
    
    def get_numbers(self):
        return self.tape