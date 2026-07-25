import heapq

ROWS = 6
COLS = 6

# Up, Down, Left, Right
DIRS = [(-1,0),(1,0),(0,-1),(0,1)]


def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])


def astar(grid, start, goal):
    pq = []
    heapq.heappush(pq, (0, start))

    came_from = {}
    g = {start: 0}

    while pq:
        _, current = heapq.heappop(pq)

        if current == goal:
            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            return path[::-1]

        for dx, dy in DIRS:

            nx = current[0] + dx
            ny = current[1] + dy

            if not (0 <= nx < ROWS and 0 <= ny < COLS):
                continue

            if grid[nx][ny] == 1:
                continue

            new_cost = g[current] + 1

            if (nx, ny) not in g or new_cost < g[(nx, ny)]:
                g[(nx, ny)] = new_cost

                priority = new_cost + heuristic((nx, ny), goal)

                heapq.heappush(pq, (priority, (nx, ny)))

                came_from[(nx, ny)] = current

    return None
