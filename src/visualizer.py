import pygame

WIDTH = 600
ROWS = 20
CELL_SIZE = WIDTH // ROWS

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREY = (128, 128, 128)

def draw(win, grid, path, start, end):
    win.fill(WHITE)

    for row in grid:
        for node in row:
            color = WHITE
            if node.obstacle:
                color = GREY

            pygame.draw.rect(
                win,
                color,
                (node.col * CELL_SIZE, node.row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            )

    for node in path:
        pygame.draw.rect(
            win,
            BLUE,
            (node.col * CELL_SIZE, node.row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

    pygame.draw.rect(win, GREEN, (start.col * CELL_SIZE, start.row * CELL_SIZE, CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(win, RED, (end.col * CELL_SIZE, end.row * CELL_SIZE, CELL_SIZE, CELL_SIZE))

    pygame.display.update()