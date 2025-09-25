class Tape:
    def __init__(self, numbers):
        self.tape = numbers[:]

        # Selection sort state
        self.selection_i = 0
        self.selection_j = 0
        self.selection_min = 0
        self.selection_step = 0  # corresponds to pseudocode lines

        # Insertion sort state
        self.insertion_i = 1
        self.insertion_j = 0
        self.insertion_step = 0  # corresponds to pseudocode lines
        self.sub_step = 0         # 0 = compare, 1 = swap/advance


    def selection_sort_step(self):
        size = len(self.tape)
        if self.selection_i >= size - 1:
            return False

        # Start new outer loop
        if self.selection_j <= self.selection_i:
            self.selection_j = self.selection_i
            self.selection_min = self.selection_i

        # Search for minimum
        if self.selection_j < size:
            self.selection_step = 3  # "Procurar menor à direita de mi"
            current_value = self.tape[self.selection_j]
            min_value = self.tape[self.selection_min]
            if current_value < min_value:
                self.selection_min = self.selection_j
            self.selection_j += 1
            return True

        # Swap after scanning
        self.selection_step = 4  # "Trocar menor com número à direita de ms"
        self.tape[self.selection_i], self.tape[self.selection_min] = \
            self.tape[self.selection_min], self.tape[self.selection_i]

        # Move to next outer loop
        self.selection_i += 1
        self.selection_j = self.selection_i
        self.selection_min = self.selection_i
        return True

    def get_selection_data(self):
        return {
            "i": self.selection_i,
            "j": self.selection_j - 1,  # adjust to last compared index
            "min": self.selection_min,
            "array": self.tape,
            "line": self.selection_step
        }

    def insertion_sort_step(self):
        size = len(self.tape)
        if self.insertion_i >= size:
            return False  # sorting finished

        # Handle sub-steps
        if self.sub_step == 0:
            # Compare j and j+1
            if self.insertion_j >= 0 and self.tape[self.insertion_j] > self.tape[self.insertion_j + 1]:
                self.insertion_step = 4  # "Se esquerda da mi > direita:"
            else:
                self.insertion_step = 4  # still highlight compare even if no swap
            self.sub_step = 1
            return True

        elif self.sub_step == 1:
            # Perform swap if necessary
            if self.insertion_j >= 0 and self.tape[self.insertion_j] > self.tape[self.insertion_j + 1]:
                self.tape[self.insertion_j], self.tape[self.insertion_j + 1] = \
                    self.tape[self.insertion_j + 1], self.tape[self.insertion_j]
                self.insertion_step = 5  # "Troque os números de lugar"
                self.insertion_j -= 1
            else:
                # No swap, advance ms
                self.insertion_i += 1
                self.insertion_j = self.insertion_i - 1
                self.insertion_step = 7  # "Avance ms"
            self.sub_step = 0
            return True


    def get_insertion_data(self):
        return {
            "i": self.insertion_i - 1,
            "j": max(0, self.insertion_j),
            "array": self.tape,
            "line": self.insertion_step
        }