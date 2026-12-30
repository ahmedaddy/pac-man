*This project has been created as part of the 42 curriculum by aaddy, jgaadi.*

# Pac-Man

## Description

Clear ten timed mazes in this Python and Pygame game. Eat every regular and super pac-gum before time runs out. Four ghosts patrol the corridors, but a super pac-gum lets you eat them for five seconds. Your score and remaining lives carry over to the next level.

## Instructions

Use Python 3.10 or newer and [uv](https://docs.astral.sh/uv/). From the repository root, install the dependencies and start the game.

```sh
uv sync --no-install-project
uv run python -m src.pac-man config.json
```

No compilation is needed. With the project environment activated, you can also use `make run`. To build the Linux executable with PyInstaller, run `make package`, then `make run-package`.

| Action | Control |
| --- | --- |
| Move | Arrow keys or WASD |
| Pause or resume | Esc |
| Select a menu option | Left click |
| Quit during gameplay | Q |
| Toggle invincibility or freeze ghosts | F or G, respectively |
| Skip a level or toggle quadruple speed | H or J, respectively |

## Configuration

Pass one JSON file when launching from source. Start with [config.json](config.json). Lines beginning with `#` after optional whitespace are ignored. Use non-negative integers for numeric settings.

The first eight keys are required. Missing required keys stop startup even though [Config](src/config.py) defines defaults. Unknown keys are ignored.

| Key | Code default | Supplied file | Purpose |
| --- | --- | --- | --- |
| `high_score_filename` | `high_scores.json` | `high_scores.json` | Local score file |
| `player_speed` | 4 | 4 | Pixels per movement update |
| `player_lives` | 3 | 3 | Starting lives |
| `level_timer` | 90 | 33 | Seconds per level |
| `numbers_of_gums` | 0 | 20 | Initial regular pac-gum count |
| `points_per_gum` | 10 | 10 | Regular pac-gum points |
| `points_per_super_gum` | 50 | 50 | Super pac-gum points |
| `points_per_ghost` | 200 | 100 | Edible ghost points |
| `GUM_SIZE` | 5 | 5 | Regular pac-gum radius in pixels |

Each level advance adds five regular pac-gums. The game currently resets lives to three when starting a new game, even if `player_lives` differs.

## Highscore

After a win or loss, enter a name of up to ten letters, digits or spaces and click **Submit**. The game keeps the best score for each name and displays the top ten in descending order. We chose local JSON because it persists between sessions, works offline and is easy to inspect without a database.

## Maze Generation

[create_levels](src/pac-man.py) calls the assigned [A-Maze-ing package](mazegenerator/) once per entry in `Config.LEVEL_SETTINGS`. It passes the size, seed and `perfect=False` to allow alternative routes. The engine decodes each integer in the generated grid into four wall flags. The current settings use seed 42 for level one and seed 1 for the remaining levels, so layouts are reproducible.

## Implementation

The game loop handles input, movement, collisions, timers and drawing. Characters turn at cell boundaries. One ghost uses breadth-first search (BFS) to chase the player along a shortest path, another targets a neighboring cell, and two move randomly. Edible ghosts use BFS distances to avoid nearby danger on their way home.

## General Software Architecture

- [Main](src/pac-man.py) uses [CLI](src/cli.py) and [Config](src/config.py) to load settings, generate levels and start [GameEngine](src/game.py).
- `GameEngine` manages the maze, pellets, characters and transitions between the menu, gameplay and score entry.
- [Pacman](src/pacman.py) and [Ghosts](src/ghost.py) inherit movement and wall checks from [Player](src/player.py).
- [Mainmenu](src/main_menu.py), [ScoreRecorder](src/score_recorder.py) and [CheatMode](src/cheat_mode.py) handle navigation, score saving and evaluation shortcuts.

## Project Management

We divided work by feature and used Git commits and merges to track progress and integrate changes. so we both work on the front game and the background.
one go hundle the main menu and pacman logic , other hundle the ghost logic and graphic theme of game in general. than we add feature toghether.

## Resources

- [Pygame documentation](https://www.pygame.org/docs/) covers events, surfaces, sprites and timing.
- [Python deque documentation](https://docs.python.org/3/library/collections.html#collections.deque) explains the queue used by BFS.
- [Introduction to pathfinding](https://www.redblobgames.com/pathfinding/a-star/introduction.html) illustrates grid searches and path reconstruction.

We used AI to discuss ghost movement and escape strategies, review BFS and neighbor detection, add docstrings and type hints, resolve mypy errors and prepare the project documentation.
