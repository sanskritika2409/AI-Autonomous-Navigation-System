import heapq

def heuristic(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

def get_neighbors(grid, node):
    neighbors = []
    r, c = node.row, node.col

    if r > 0 and not grid[r-1][c].obstacle:
        neighbors.append(grid[r-1][c])
    if r < len(grid)-1 and not grid[r+1][c].obstacle:
        neighbors.append(grid[r+1][c])
    if c > 0 and not grid[r][c-1].obstacle:
        neighbors.append(grid[r][c-1])
    if c < len(grid)-1 and not grid[r][c+1].obstacle:
        neighbors.append(grid[r][c+1])

    return neighbors

def a_star(grid, start, end):
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score = {node: float("inf") for row in grid for node in row}
    g_score[start] = 0

    f_score = {node: float("inf") for row in grid for node in row}
    f_score[start] = heuristic(start.get_pos(), end.get_pos())

    while open_set:
        current = heapq.heappop(open_set)[1]

        if current == end:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        for neighbor in get_neighbors(grid, current):
            temp_g = g_score[current] + 1

            if temp_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g
                f_score[neighbor] = temp_g + heuristic(neighbor.get_pos(), end.get_pos())
                heapq.heappush(open_set, (f_score[neighbor], neighbor))

    return []