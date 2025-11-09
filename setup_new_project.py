import subprocess
import os

# Команды для выполнения
commands = [
    ["poetry", "install"],  # Установить зависимости проекта
    ["poetry", "add", "--group", "lint", "flake8"],  # Установить flake8 в группу lint
    ["poetry", "add", "--group", "lint", "mypy"],  # Установить mypy в группу lint
    ["poetry", "add", "--group", "lint", "black"],  # Установить black в группу lint
    ["poetry", "add", "--group", "lint", "isort"],  # Установить isort в группу lint
    ["poetry", "add", "--group", "dev", "pytest"],  # Установить pytest в группу dev
    ["poetry", "add", "--group", "dev", "pytest-cov"],  # Установить pytest-cov в группу dev
]

# Функция для выполнения команды
def run_command(command):
    try:
        print(f"Executing: {' '.join(command)}")
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {' '.join(command)}")
        print(e.stderr)

# Добавление настроек в pyproject.toml
def update_pyproject_toml():
    pyproject_path = "pyproject.toml"
    mypy_config = """
[tool.mypy]
disallow_untyped_defs = true
warn_return_any = true
"""
    black_config = """
[tool.black]
line-length = 119
"""
    isort_config = """
[tool.isort]
line_length = 119
"""
    try:
        if os.path.exists(pyproject_path):
            with open(pyproject_path, "a", encoding="utf-8") as f:
                f.write(mypy_config)
                f.write(black_config)
                f.write(isort_config)
            print("Updated pyproject.toml with mypy, black, and isort settings.")
        else:
            print(f"File {pyproject_path} not found. Please ensure you are in the correct directory.")
    except Exception as e:
        print(f"Error updating pyproject.toml: {e}")

# Создание файла .flake8
def create_flake8_file():
    flake8_content = """[flake8]
max-line-length = 119
ignore = E203, W503
exclude = .git, __pycache__, venv, .venv
"""
    try:
        with open(".flake8", "w", encoding="utf-8") as f:
            f.write(flake8_content)
        print("Created .flake8 file with the specified configuration.")
    except Exception as e:
        print(f"Error creating .flake8 file: {e}")

# Выполнение всех команд
for cmd in commands:
    run_command(cmd)

# Настройка файлов
update_pyproject_toml()
create_flake8_file()

print("All tasks completed!")
