class Node:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.obstacle = False

    def get_pos(self):
        return (self.row, self.col)

    def __lt__(self, other):
        return False