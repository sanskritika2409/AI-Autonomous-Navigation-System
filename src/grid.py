from src.node import Node

ROWS = 20

def make_grid():
    grid = []
    for i in range(ROWS):
        grid.append([])
        for j in range(ROWS):
            grid[i].append(Node(i, j))
    return grid

def add_obstacles(grid):
    # Horizontal wall
    for i in range(5, 15):
        grid[10][i].obstacle = True

    # Vertical wall
    for i in range(3, 12):
        grid[i][7].obstacle = True