def create_levels() -> list:
    """
    Create levels for the game based on the configuration settings.
    returns:
        list: A list of generated levels.
    """
    levels = []
    for settings in Config.LEVEL_SETTINGS:
        maze = MazeGenerator(
            size=(settings['size']),
            perfect=False,
            entry_cell=(1, 1),
            exit_cell=(-1, -1),
            seed=settings["seed"]
        )
        levels.append(maze.maze)

    return levels


class Main:

    def run(self) -> None:
        cli_command = CLI()
        cli_command.load_json_file()
        config_dict = cli_command.config_dict
        if not isinstance(config_dict, dict):
            raise ValueError("Expected a JSON object in the config file.")
        if not Utils.check_config(config_dict):
            return
        config_dict = {
            key.upper(): value for key, value in config_dict.items()}
        config = Config()
        config.load_config(config_dict)
        levels = create_levels()
        game = GameEngine(config, levels)
        game.gameLoop()


if __name__ == "__main__":
    try:
        from mazegenerator import MazeGenerator
        from src.config import Config
        from src.game import GameEngine
        from src.cli import CLI
        from src.utils import Utils
    except ImportError as e:
        print(f"Error importing modules: {e}")
        raise SystemExit(1)
    except Exception as e:
        print(f"An unexpected error occurred during imports: {e}")
        raise SystemExit(1)
    try:
        main = Main()
        main.run()
    except Exception as e:
        print(f"An unexpected error occurred during execution: {e}")
        raise SystemExit(1)
