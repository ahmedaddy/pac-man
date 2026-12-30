*This project has been created as part of the 42 curriculum by aaddy, jgaadi*

# Pac-Man

## Description

Pac-Man is a playable recreation of the classic arcade game, written in Python
with Pygame. The player guides Pac-Man through generated mazes, collects
pacgums and super-pacgums, avoids ghosts, and tries to complete every level.

The project was created for the 42 “Pacman — Ghosts! More ghosts!” subject.
It focuses on object-oriented design, robust configuration handling, a graphical
user interface, persistent highscores, and integration with an external
A-Maze-ing maze generator package.

The game includes a main menu, instructions screen, highscore screen, game HUD,
pause menu, victory screen, and game-over screen. A run contains ten levels by
default. The player keeps the score and remaining lives while progressing from
one level to the next.

## Requirements

Python 3.10 or newer, Pygame 2.6 or newer, and a desktop environment capable
of opening a Pygame window are required. `uv` is recommended for installation.

## Instructions

Install the dependencies from the repository root:

```bash
make install
```

Start the game with the supplied configuration file:

```bash
make run
```

The equivalent direct command is:

```bash
python3 -m src.pac-man config.json
```

The command-line interface expects one JSON configuration-file argument. If the
file is missing, unreadable, or invalid, the program prints an error and exits
cleanly. Lines beginning with `#` are ignored, so comments can be added to a
configuration file.

Useful development commands are `make debug`, `make lint`, and `make clean`.

`make lint` runs Flake8 and Mypy with the flags required by the subject. The
game assets are stored in `src/assets`, and the highscore file is created in the
working directory.

## Controls

| Action | Key |
| --- | --- |
| Move | Arrow keys or WASD |
| Pause | Escape |
| Return to menu while paused | Q |
| Open or close cheat mode | C |

In cheat mode, press `F` for invincibility, `G` to freeze ghosts, `H` to skip a
level, and `J` to increase Pac-Man’s speed. These options exist to make peer
review and testing easier.

## Configuration

The default file is `config.json`. Keys are case-insensitive because the loader
normalizes their names before applying them to the `Config` object. Unknown keys
are ignored. Integer settings are validated and must be non-negative.

| Key | Default | Meaning |
| --- | ---: | --- |
| `high_score_filename` | `high_scores.json` | Persistent score file |
| `player_speed` / `player_lives` | `4` / `3` | Speed / starting lives |
| `points_per_gum` | `10` | Regular pacgum points |
| `points_per_super_gum` | `50` | Super-pacgum points |
| `points_per_ghost` | `100` | Ghost points |
| `level_timer` | `33` | Timer value in supplied file |
| `numbers_of_gums` / `GUM_SIZE` | `20` / `5` | Gum count / size |

The code also provides safe internal defaults, including a 1080x720 window,
32-pixel maze cells, three lives, and a 90-second level timer. Configuration
values are intended to be changed during evaluation without changing source
code.

## Highscore

Scores are stored in the JSON file named by `high_score_filename`; the supplied
configuration uses `high_scores.json`. The file has this structure:

```json
{
  "scores": [
    {"player_name": "PLAYER", "score": 1200}
  ]
}
```

At the end of a win or loss, the player can enter a name of up to ten
characters. Names accept alphanumeric characters and spaces. A player name is
kept once, and a new result replaces that player’s score only when it is higher.
The menu displays the scores in descending order and shows at most ten entries.

The score recorder handles a missing score file by creating a new score list and
validates the loaded JSON structure. Keeping the data in a small local JSON file
makes the feature transparent, portable, and easy to inspect or reset.

## Maze Generation

The project uses the assigned `mazegenerator` package without modifying its
implementation. `src/pac-man.py` creates one `MazeGenerator` instance for each
entry in `Config.LEVEL_SETTINGS` and reads the generator’s `maze` property.

The game passes `perfect=False` so that corridors can contain loops, uses
`(1, 1)` as the entry cell, and uses a fixed seed for the first level. The
remaining configured levels currently use their listed seeds and dimensions.
Each integer in the returned grid stores wall bits: north `1`, east `2`, south
`4`, and west `8`. `GameEngine` converts those values into `Cell` objects before
placing Pac-Man, ghosts, and collectibles.

## Implementation

The application is organized around a Pygame event loop. The command-line
loader reads and validates the JSON file, `Config` applies settings, and the
main entry point creates the levels and starts `GameEngine`.

`GameEngine` owns the current game state, level transitions, timing, drawing,
collision checks, score changes, and pause behavior. Pac-Man and ghosts share
movement helpers for grid alignment and wall-aware navigation. Ghosts use BFS
pathfinding when pursuing Pac-Man and choose safer routes when edible.

The game stores UI controls in reusable `Button` and `Input` components. The
custom `Font` renderer loads the supplied pixel-art character images, allowing
the interface to use the project’s arcade-style visual language.

## General Software Architecture

`src/pac-man.py` connects the CLI, `Config`, the external `MazeGenerator`, and
`GameEngine`. The engine coordinates `Pacman`/`Player`, `Ghosts`, `Cell`, and
`Pacgum`, as well as `Mainmenu`, `CheatMode`, and `ScoreRecorder`. Reusable
`Button`, `Input`, and `Font` components provide the UI, while `utils.py`
contains JSON, collision, font, and configuration helpers.

## Project Management

The repository uses a review-oriented workflow: requirements are taken from the
subject, features are implemented as separate modules, and the project is
checked with linting and manual gameplay validation. Source, configuration,
assets, dependency lockfile, and packaging specification are tracked in the
repository. Project-management notes and evaluation material are maintained
with the project artifacts.
Here is the link of github that shows the process of the game dvelopment :
https://github.com/ahmedaddy/pac-man

## Resources

- [Pygame documentation](https://www.pygame.org/docs/) — graphics, events, timing, and input.
- [Python documentation](https://docs.python.org/3/) — language and standard-library reference.
- [Python `json` documentation](https://docs.python.org/3/library/json.html) — configuration and highscore serialization.
- [Breadth-first search](https://en.wikipedia.org/wiki/Breadth-first_search) — basis for ghost pathfinding.
- [Pac-Man on Wikipedia](https://en.wikipedia.org/wiki/Pac-Man) — historical and gameplay reference.

AI tools were used as learning and documentation assistants throughout this project.
