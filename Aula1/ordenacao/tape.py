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
        self.key = None
        self.inserting = False
        self.insertion_step = 0  # corresponds to pseudocode lines

    # ---------------------------
    # Selection Sort
    # ---------------------------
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

    # ---------------------------
    # Insertion Sort
    # ---------------------------
    def insertion_sort_step(self):
        size = len(self.tape)
        if self.insertion_i >= size:
            return False

        # Pick key
        if not self.inserting:
            self.key = self.tape[self.insertion_i]
            self.insertion_j = self.insertion_i - 1
            self.inserting = True
            self.insertion_step = 1  # "chave ← A[i]"
            return True

        # Shift elements while greater than key
        if self.insertion_j >= 0 and self.tape[self.insertion_j] > self.key:
            self.tape[self.insertion_j + 1] = self.tape[self.insertion_j]
            self.insertion_j -= 1
            self.insertion_step = 4  # "A[j+1] ← A[j]"
            return True

        # Place key
        self.tape[self.insertion_j + 1] = self.key
        self.insertion_i += 1
        self.inserting = False
        self.insertion_step = 6  # "A[j+1] ← chave"
        return True

    def get_insertion_data(self):
        return {
            "i": self.insertion_i,
            "j": self.insertion_j,
            "key": self.key,
            "array": self.tape,
            "line": self.insertion_step
        }