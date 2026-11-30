"""Start the game by generating and displaying a maze with its actors."""

from ghost import Ghost
from maze import Maze
from pacman import Pacman
from pellet import Pellet

KEY_DIRECTIONS = {
    "w": "up",
    "a": "left",
    "s": "down",
    "d": "right",
    "up": "up",
    "left": "left",
    "down": "down",
    "right": "right",
}


def read_keypress():
    """Read one key without requiring the user to press Enter."""
    import msvcrt

    key = msvcrt.getch()
    if key in (b"\x00", b"\xe0"):
        arrow_keys = {
            b"H": "up",
            b"K": "left",
            b"P": "down",
            b"M": "right",
        }
        return arrow_keys.get(msvcrt.getch(), "")

    return key.decode("ascii", errors="ignore").lower()


def move_pacman(maze, pacman, key, pellets):
    """Move Pac-Man one tile for a valid keypress, stopping at walls."""
    direction = KEY_DIRECTIONS.get(key)
    if direction is None:
        return False

    x, y = pacman.getPosition()
    dx, dy = {
        "up": (0, -1),
        "left": (-1, 0),
        "down": (0, 1),
        "right": (1, 0),
    }[direction]
    next_x, next_y = x + dx, y + dy

    if (
        not 0 <= next_y < len(maze.grid)
        or not 0 <= next_x < len(maze.grid[next_y])
        or maze.grid[next_y][next_x] == "#"
    ):
        return False

    pacman.move(direction)
    for pellet in pellets:
        if (pellet.x, pellet.y) == (next_x, next_y) and not pellet.collected:
            pacman.collectPellet(pellet.collect())
            break
    return True


def main():
    maze = Maze()
    floor_positions = [
        (x, y)
        for y, row in enumerate(maze.grid)
        for x, tile in enumerate(row)
        if tile != "#"
    ]

    if len(floor_positions) < 2:
        raise ValueError("The maze must have at least two floor tiles")

    pacman_position = floor_positions[0]
    ghost_position = floor_positions[-1]
    pacman = Pacman(*pacman_position)
    ghost = Ghost(*ghost_position)
    pellets = [
        Pellet(x=x, y=y)
        for x, y in floor_positions
        if (x, y) not in (pacman_position, ghost_position)
    ]

    print("Use WASD or the arrow keys to move Pac-Man. Press Q to quit.")
    maze.drawMaze(pacman, ghost, pellets, pacman.getScore())

    while True:
        key = read_keypress()
        if key == "q":
            break
        if move_pacman(maze, pacman, key, pellets):
            game_over = pacman.getPosition() == (ghost.x, ghost.y)
            if not game_over:
                ghost.moveRandomly(maze.grid)
                game_over = pacman.getPosition() == (ghost.x, ghost.y)
            won = not game_over and all(pellet.collected for pellet in pellets)

            print("\033[2J\033[H", end="")
            print("Use WASD or the arrow keys to move Pac-Man. Press Q to quit.")
            maze.drawMaze(pacman, ghost, pellets, pacman.getScore())
            if game_over:
                print("GAME OVER")
                break
            if won:
                print("YOU WIN!")
                break


if __name__ == "__main__":
    main()
