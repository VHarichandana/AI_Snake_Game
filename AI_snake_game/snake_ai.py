import random
import heapq


# Snake AI logic for Streamlit


class SnakeGameAI:
    def __init__(self, grid_size=10, max_steps=None):
        self.grid_size = grid_size
        self.snake = [(grid_size // 2, grid_size // 2)]
        self.food = self.generate_food()
        self.score = 0
        self.steps = 0
        self.max_steps = max_steps if max_steps else grid_size * grid_size * 2

   
    # Generate food
    
    def generate_food(self):
        while True:
            f = (random.randint(0, self.grid_size-1), random.randint(0, self.grid_size-1))
            if f not in self.snake:
                return f

    
    # Print grid as string (for Streamlit display)
    
    def get_grid_string(self):
        grid = [['.' for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        for x, y in self.snake[1:]:
            grid[y][x] = 'S'
        head_x, head_y = self.snake[0]
        grid[head_y][head_x] = 'H'
        fx, fy = self.food
        grid[fy][fx] = 'F'
        return "\n".join([" ".join(row) for row in grid])

   
    # Heuristic for A* (Manhattan distance)
    
    def heuristic(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    
    # A* pathfinding to move snake towards food

    def a_star_move(self):
        start = self.snake[0]
        goal = self.food
        snake_body = set(self.snake)
        open_set = []
        heapq.heappush(open_set, (0, start))
        came_from = {}
        g_score = {start: 0}
        f_score = {start: self.heuristic(start, goal)}

        while open_set:
            _, current = heapq.heappop(open_set)
            if current == goal:
                # Reconstruct path
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.reverse()
                if path:
                    next_cell = path[0]
                    dx = next_cell[0] - start[0]
                    dy = next_cell[1] - start[1]
                    return (dx, dy)
                else:
                    return (0, 0)
            neighbors = [(current[0]+1,current[1]),(current[0]-1,current[1]),
                         (current[0],current[1]+1),(current[0],current[1]-1)]
            for n in neighbors:
                if (0 <= n[0] < self.grid_size and 0 <= n[1] < self.grid_size and n not in snake_body):
                    tentative_g = g_score[current] + 1
                    if n not in g_score or tentative_g < g_score[n]:
                        came_from[n] = current
                        g_score[n] = tentative_g
                        f_score[n] = tentative_g + self.heuristic(n, goal)
                        heapq.heappush(open_set, (f_score[n], n))
        # No path found
        return (0, 0)

    
    # Advance game by one step
    # Returns False if game over
    
    def step(self):
        self.steps += 1
        move = self.a_star_move()
        if move == (0,0):
            # No move possible, game over
            return False

        dx, dy = move
        new_head = (self.snake[0][0] + dx, self.snake[0][1] + dy)

        # Terminal conditions
        if (new_head[0] < 0 or new_head[0] >= self.grid_size or
            new_head[1] < 0 or new_head[1] >= self.grid_size or
            new_head in self.snake or self.steps > self.max_steps):
            return False

        self.snake.insert(0, new_head)

        # Check food
        if new_head == self.food:
            self.score += 10
            while True:
                self.food = self.generate_food()
                if self.food not in self.snake:
                    break
        else:
            self.snake.pop()

        return True