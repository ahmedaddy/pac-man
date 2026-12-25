import json
from typing import Any


class Utils:
    @staticmethod
    def collidepos(
        first: tuple[int, int, int, int],
        second: tuple[int, int, int, int]
    ) -> bool:
        """Check overlap between two (x, y, width, height) areas.

        Positions are the top-left corners. Touching edges and areas
        with nonpositive dimensions do not count as collisions.
        """
        x1, y1, width1, height1 = first
        x2, y2, width2, height2 = second

        return (
            x1 < x2 + width2 and x1 + width1 > x2
            and y1 < y2 + height2 and y1 + height1 > y2
        )

    @staticmethod
    def read_json_file(path: str) -> Any:
        """
        Read a JSON file and return its contents.
        Args:
            path (str): The path to the JSON file.
        Returns:
            Any: The contents of the JSON file, or None if an error occurs.
        """
        try:
            with open(path, "r") as handle:
                return json.load(handle)
        except FileNotFoundError:
            print(f"Error: file not found, path: {path}")
            exit(1)
        except PermissionError:
            print(f"Error: permission denied to read file, path: {path}")
            exit(1)
        except json.JSONDecodeError:
            print(f"Error: invalid JSON in file, path: {path}")
            exit(1)
        except IsADirectoryError:
            print(f"Error: expected a file , path: {path}")
            exit(1)
        except Exception:
            print(f"Error: an error occurred while reading the file, \
path: {path}")
        exit(1)

    @staticmethod
    def check_config(config: dict) -> bool:
        required_keys = [
            "high_score_filename",
            "player_speed",
            "player_lives",
            "level_timer",
            "points_per_ghost",
            "points_per_super_gum",
            "points_per_gum",
            "numbers_of_gums",
            "level_timer"
        ]
        print("Checking configuration...")
        for key in required_keys:
            if key not in config:
                print(f"Error: missing required key in config: {key}")
                return False

        return True
