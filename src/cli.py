from __future__ import annotations
from typing import Any

from pathlib import Path
import sys
import argparse
import json


class CLI():
    def __init__(self) -> None:
        self.parser = argparse.ArgumentParser()
        self.config_content: str | None = None
        self.config_dict: dict[str, Any] | None = None

    def load_cli(self) -> str:
        if getattr(sys, "frozen", False) and len(sys.argv) == 1:
            return str(Path(__file__).resolve().parent.parent / "config.json")
        self.parser.add_argument(
            "config_file",
            type=str,
            help="path to json file that contain all config of the game")

        arg = self.parser.parse_args()

        return str(arg.config_file)

    def load_json_file(self) -> None:
        config_path = self.load_cli()

        try:
            with open(config_path, 'r', encoding='utf-8') as file:
                config_content = file.read()
        except FileNotFoundError:
            print("Error: Config file not found.")
            raise SystemExit(1)
        except PermissionError:
            print("Error: Permission denied to read config file.")
            raise SystemExit(1)
        except IsADirectoryError:
            print("Error: Expected a file but found a directory.")
            raise SystemExit(1)
        except json.decoder.JSONDecodeError:
            print("Error: Invalid JSON format in config file.")
            raise SystemExit(1)
        except Exception as e:
            print(f"Error: An unexpected error occurred - {e}")
            raise SystemExit(1)

        self.config_content = config_content
        self.remove_comment()
        try:
            config_dict = json.loads(self.config_content)
        except FileNotFoundError:
            print("Error: Config file not found.")
            raise SystemExit(1)
        except PermissionError:
            print("Error: Permission denied to read config file.")
            raise SystemExit(1)
        except IsADirectoryError:
            print("Error: Expected a file but found a directory.")
            raise SystemExit(1)
        except json.decoder.JSONDecodeError:
            print("Error: we got a problem in loading json file.")
            raise SystemExit(1)
        except Exception as e:
            print(f"Error: An unexpected error while parsing JSON - {e}")
            raise SystemExit(1)
        self.config_dict = config_dict

    def remove_comment(self) -> None:
        """Strip comment lines after load_json_file has populated the text."""
        clean_content = ""

        for line in str(self.config_content).split('\n'):
            if line.lstrip().startswith('#'):
                continue

            clean_content += line + '\n'

        self.config_content = clean_content
