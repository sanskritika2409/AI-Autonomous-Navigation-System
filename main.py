print("Program started...")
import pygame
from src.grid import make_grid, add_obstacles
from src.astar import a_star   # ✅ FIXED
from src.visualizer import draw, WIDTH
from src.grid import ROWS

def main():
    pygame.init()
    win = pygame.display.set_mode((WIDTH, WIDTH))
    pygame.display.set_caption("AI Autonomous Navigation System")

    grid = make_grid()
    add_obstacles(grid)

    start = grid[0][0]
    end = grid[ROWS-1][ROWS-1]

    path = a_star(grid, start, end)

    run = True
    clock = pygame.time.Clock()
    i = 0

    while run:
        clock.tick(5)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        draw(win, grid, path[:i], start, end)

        if i < len(path):
            i += 1

    pygame.quit()

if __name__ == "__main__":
    main()