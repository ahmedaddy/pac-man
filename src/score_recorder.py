from __future__ import annotations
try:
    from .config import Config

    import pygame
    from .components import Input, Button
    import json
    from pathlib import Path
    from .utils import Font
except ImportError as e:
    print(f"Error importing modules: {e}")
    raise SystemExit(1)
except Exception as e:
    print(f"An unexpected error occurred during imports: {e}")
    raise SystemExit(1)


class ScoreRecorder:
    """
    A class to handle the score recording functionality in the game.
    """
    def __init__(self, screen: pygame.Surface, config: Config) -> None:
        """
        Initialize the score recorder.
        """
        pygame.display.set_caption("Record Score --- Pac-Man")
        self.config = config
        self.screen = screen
        self.input = Input(
            (self.config.WIDTH // 2) - 200 / 2,
            (self.config.HEIGHT // 2) - 50 / 2, 200, 50)
        self.font = Font()
        self.font_dir = Path(__file__).parent / "assets" / "ASCII"
        self.submit_button = Button(
            (self.config.WIDTH // 2) - 100 / 2,
            (self.config.HEIGHT // 2) - 50 / 2 + 100, 100, 50,
            "Submit", "blue", "lightblue", "white")
        self.score_button = Button(
            (self.config.WIDTH // 2) - 200 / 2,
            (self.config.HEIGHT // 2) - 50 / 2 - 100,
            200, 50, "", "#001219", "#001219", "white", scale=4)
        self.game_over_button = Button(
            (self.config.WIDTH // 2) - 200 / 2,
            (self.config.HEIGHT // 2) - 50 / 2 - 175,
            200, 50, "Game Over", "#001219", "#001219", "white", scale=4)
        self.win_button = Button(
            (self.config.WIDTH // 2) - 200 / 2,
            (self.config.HEIGHT // 2) - 50 / 2 - 175,
            200, 50, "You Win!", "#001219", "#001219", "white", scale=4)
        self.error_button = Button(
            (self.config.WIDTH // 2) - 300 / 2,
            (self.config.HEIGHT // 2) - 50 / 2 + 175,
            300, 50, "", "#001219", "#001219", "white", scale=4)
        self.error_message = ""

    def draw(self, score: int, state: int) -> None:
        """
        Draw the score recording interface on the screen.
        params:
            score: The score to display.
            state: The game state (1 for win, 2 for game over).
        """
        self.screen.fill("#001219")

        self.score_button.text = f"Your Score is {score}"
        self.score_button.draw(self.screen)

        self.input.draw(self.screen)
        self.submit_button.draw(self.screen)
        if state == 2:
            self.game_over_button.draw(self.screen)
        elif state == 1:
            self.win_button.draw(self.screen)
        if self.error_message:
            self.error_button.text = self.error_message
            self.error_button.draw(self.screen)

    def handle_event(
            self,
            event: pygame.event.Event,
            score: int
            ) -> str | None:
        """
        Handle events for the score recorder.
        params:
            event: The pygame event to handle.
            score: The score to record.
        returns:
            str | None: "menu" if the score was successfully recorded,
            or None if no action was taken.
        """

        if self.submit_button.handle_button_events(event):
            player_name = self.input.text

            if player_name:
                try:
                    score_file = Path(self.config.HIGH_SCORE_FILENAME)
                    with score_file.open("r", encoding="utf-8") as f:
                        high_scores = json.load(f)
                except FileNotFoundError:
                    print("High score file not found. Creating a new one.")
                    high_scores = {"scores": []}
                except json.JSONDecodeError:
                    print("High score file is corrupted.")
                    raise SystemExit(1)
                except PermissionError:
                    print("Permission denied to read high score file.")
                    raise SystemExit(1)
                except IsADirectoryError:
                    print("Expected a file but found a directory.")
                    raise SystemExit(1)
                except Exception as e:
                    print(f"Error reading high score file: {e}")
                    raise SystemExit(1)

                if (not isinstance(high_scores, dict) or
                        not isinstance(high_scores.get("scores"), list)):
                    high_scores = {"scores": []}

                if not isinstance(score, int):
                    try:
                        score = int(score)
                    except ValueError:
                        score = 0

                if player_name in [
                    player["player_name"] for player in high_scores["scores"]
                ]:
                    for player in high_scores["scores"]:
                        if player["player_name"] == player_name:
                            if player["score"] < score:
                                player["score"] = score
                            break
                else:
                    high_scores["scores"].append(
                        {
                            "player_name": player_name,
                            "score": score
                        }
                    )

                with score_file.open("w", encoding="utf-8") as f:
                    json.dump(high_scores, f, indent=2)
                self.input.text = ""
                return "menu"
            else:
                self.error_message = "Please enter a name before submitting."
                print("Please enter a name before submitting.")

        self.input.handle_event(event)

        return None
