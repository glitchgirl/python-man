# python-man

A small, terminal-based Pac-Man scene. Run it with:

```console
python main.py
```

The generated maze displays `#` for walls, `.` for pellets, `P` for Pac-Man,
and `G` for the ghost. Move Pac-Man with WASD or the arrow keys; walls block
movement. Press Q to quit. Pellets disappear when Pac-Man moves onto them;
each pellet is worth one point, and the total score is displayed below the
maze. The ghost moves randomly by one open tile after each successful
Pac-Man move. If Pac-Man and the ghost occupy the same tile, the game ends
with a GAME OVER message. Collect every pellet without being caught to win;
the game displays a YOU WIN message.
