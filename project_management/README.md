# Project management

This retrospective summarizes work recorded in the Git history. Both teammates contributed to the game engine.

| Contributor | Examples of work | Commit |
| --- | --- | --- |
| aaddy | Added WASD movement and updated level completion to include super pac-gums | `62753cb`, `6eef679` |
| jgaadi | Documented ghost behavior, menus and cheats, and added configurable pellet counts | `23f9167`, `da7f453` |

## Integration and delivery

We combined changes on the main branch through Git merges, including `6268c69` and `d13f56d`. Later work included type checking (`1745573`), packaging with PyInstaller (`c7dc7cc`) and simplifying cheat controls (`004845d`).

Use `git show <commit>` to review a change. The [Makefile](../Makefile) provides the lint, run and packaging commands.
