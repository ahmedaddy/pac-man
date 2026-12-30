from functools import lru_cache

try:
    import json
    from typing import Any
    import os
    import pygame
except ImportError as e:
    print(f"Error: {e}. Please ensure all required modules are installed.")
    raise SystemExit(1)
except Exception as e:
    print(f"An unexpected error occurred: {e}")
    raise SystemExit(1)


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
            raise SystemExit(1)
        except PermissionError:
            print(f"Error: permission denied to read file, path: {path}")
            raise SystemExit(1)
        except json.JSONDecodeError:
            print(f"Error: invalid JSON in file, path: {path}")
            raise SystemExit(1)
        except IsADirectoryError:
            print(f"Error: expected a file , path: {path}")
            raise SystemExit(1)
        except Exception:
            print(f"Error: an error occurred while reading the file, \
path: {path}")
        raise SystemExit(1)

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

    @staticmethod
    def collidepoint(
        rect: tuple[int, int, int, int],
        point: tuple[int, int]
    ) -> bool:
        """Return True if point is inside the rectangle.

        rect = (x, y, width, height)
        """
        x, y, width, height = rect
        point_x, point_y = point

        return (
            x <= point_x < x + width
            and y <= point_y < y + height
        )


class Font:
    @staticmethod
    def load_char_image(ch: str, base_dir: str) -> Any:
        if "A" <= ch <= "Z":
            path = os.path.join(base_dir, "uppercase", f"{ch}.png")
        elif "a" <= ch <= "z":
            path = os.path.join(base_dir, "lowercase", f"{ch}.png")
        elif "0" <= ch <= "9":
            path = os.path.join(base_dir, "numbers", f"{ch}.png")
        else:
            symbol_map = {
                " ": "space.png",
                ":": "colon.png",
            }
            if ch not in symbol_map:
                return None
            path = os.path.join(base_dir, "symbols", symbol_map[ch])

        if not os.path.exists(path):
            print(f"Error: file not found, path: {path}")
            return None
        # convert_alpha() preserves the PNG transparency
        return pygame.image.load(path).convert_alpha()

    @staticmethod
    @lru_cache(maxsize=256)
    def scaled_char(ch: str, base_dir: str, scale: int) -> pygame.Surface:
        image = Font.load_char_image(ch, base_dir)
        if image is None:
            image = Font.load_char_image(" ", base_dir)
        w, h = image.get_size()
        return pygame.transform.scale(image, (w * scale, h * scale))

    def render_text(
        self, text: str, base_dir: str, scale: int = 4
    ) -> list[pygame.Surface]:
        return [self.scaled_char(ch, base_dir, scale) for ch in text]
