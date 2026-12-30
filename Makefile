PYTHON = python3
MAIN = pac-man
CONFIG_FILE = config.json

install:
		uv sync --no-install-project

run:
		$(PYTHON) -m src.$(MAIN) $(CONFIG_FILE)

debug:
		$(PYTHON) -m pudb $(MAIN) $(CONFIG_FILE)

clean:
		find . -type d -name "__pycache__" -exec rm -rf {} +
		rm -rf .mypy_cache

package:
	uv sync --locked
	uv run pyinstaller --clean --noconfirm PacMan.spec
	cp INSTRUCTIONS.txt dist/PacMan/

run-package:
	./dist/PacMan/PacMan

archive: package
	cd dist && zip -r -FS PacMan-linux.zip PacMan

lint:
		flake8 src
		mypy src --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs