import random


class Ghost:
    """A ghost that moves randomly through open maze tiles."""

    DIRECTIONS = ("up", "down", "left", "right")

    def __init__(self, x=0, y=0, direction="left"):
        self.x = x
        self.y = y
        self.changeDirection(direction)

    def changeDirection(self, direction):
        """Set the ghost's direction to one of the four valid directions."""
        if direction not in self.DIRECTIONS:
            raise ValueError("direction must be up, down, left, or right")
        self.direction = direction

    def move(self):
        """Move one position in the current direction."""
        if self.direction == "up":
            self.y -= 1
        elif self.direction == "down":
            self.y += 1
        elif self.direction == "left":
            self.x -= 1
        elif self.direction == "right":
            self.x += 1

    def moveRandomly(self, grid):
        """Move randomly to an adjacent open tile, if one is available."""
        offsets = {
            "up": (0, -1),
            "down": (0, 1),
            "left": (-1, 0),
            "right": (1, 0),
        }
        possible_moves = []
        for direction, (dx, dy) in offsets.items():
            next_x, next_y = self.x + dx, self.y + dy
            if (
                0 <= next_y < len(grid)
                and 0 <= next_x < len(grid[next_y])
                and grid[next_y][next_x] != "#"
            ):
                possible_moves.append(direction)

        if not possible_moves:
            return False

        self.changeDirection(random.choice(possible_moves))
        self.move()
        return True
