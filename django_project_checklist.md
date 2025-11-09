#  Django Checklist (Poetry + PyCharm + Git + Lint + Tests + PostgreSQL + dotenv + Structure)

---

## **1. Создание проекта в PyCharm**

1. `File → New Project`
2. `Custom environment → Generate new → Type: Poetry`
3. Указать:
   - **Base Python**: `C:\Path\to\python.exe`
   - **Poetry**: `C:\Users\username\AppData\Roaming\Python\Scripts\poetry.exe`
   - **Project location**: `C:\Users\username\yourdirectory\ProjectName`

---

## **2. Активация виртуального окружения Poetry**

**Windows (PowerShell):**
```powershell
poetry shell
```
**ИЛИ напрямую через venv Poetry:**
```powershell
.venv\Scripts\activate
```
**Linux / macOS:**
```bash
source .venv/bin/activate
```

---

## **3. Установка зависимостей**

- [ ] Установить базовые зависимости из `pyproject.toml`:
```powershell
poetry install
```

- [ ] Добавить Django:
```powershell
poetry add django
```

- [ ] Добавить драйвер PostgreSQL и dotenv:
```powershell
poetry add psycopg2-binary python-dotenv
```

- [ ] Добавить инструменты для линтинга:
```powershell
poetry add --group lint flake8 mypy black isort
```

- [ ] Добавить тестовые библиотеки:
```powershell
poetry add --group dev pytest pytest-cov pytest-django
```

- [ ] Проверить установленные зависимости:
```powershell
poetry show --tree
```

---

## **4. Инициализация Django-проекта**

```powershell
poetry run django-admin startproject config .
```

---

## **5. Настройка PostgreSQL и dotenv**

### 5.1 Создание `.env` в корне проекта
```
DEBUG=True
SECRET_KEY=django-insecure-change-me
ALLOWED_HOSTS=127.0.0.1,localhost

POSTGRES_DB=dbname
POSTGRES_USER=dbuser
POSTGRES_PASSWORD=dbpassword
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

- Добавить `.env` в `.gitignore`:
```
.env
.env.*
```

- Для генерации `SECRET_KEY` Django:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5.2 Подключение dotenv

**manage.py**
```python
import os
import sys
from dotenv import load_dotenv

load_dotenv()  # загрузка .env перед запуском Django

def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == "__main__":
    main()
```

**config/settings.py**
```python
from pathlib import Path
import os
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

SECRET_KEY = os.getenv("SECRET_KEY")
DEBUG = os.getenv("DEBUG") == "True"
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "").split(",")

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("POSTGRES_DB"),
        "USER": os.getenv("POSTGRES_USER"),
        "PASSWORD": os.getenv("POSTGRES_PASSWORD"),
        "HOST": os.getenv("POSTGRES_HOST"),
        "PORT": os.getenv("POSTGRES_PORT"),
    }
}
```

### 5.3 Проверка подключения
```powershell
poetry run python manage.py migrate
```

---

## **6. Создание Django-приложения**

```powershell
poetry run python manage.py startapp core
```
> `core` — пример. Может быть `users`, `api`, `shop` и т.д.

---

## **7. Настройка инструментов для lint + tests**

- **pyproject.toml**
```toml
[tool.black]
line-length = 119
target-version = ["py312"]

[tool.isort]
profile = "black"
line_length = 119
multi_line_output = 3
include_trailing_comma = true

[tool.mypy]
python_version = 3.12
strict = true
ignore_missing_imports = true
disallow_untyped_defs = true
plugins = ["mypy_django_plugin.main"]

[tool.django-stubs]
django_settings_module = "config.settings"
```

- **.flake8**
```
[flake8]
max-line-length = 119
ignore = E203, W503
exclude = .git, __pycache__, venv, .venv, migrations
```

- **pytest.ini**
```
[pytest]
DJANGO_SETTINGS_MODULE = config.settings
python_files = tests.py test_*.py *_tests.py
addopts = --disable-warnings --maxfail=1
```

---

## **8. GitHub репозиторий и Git**

1. Создать приватный репозиторий через веб или GitHub CLI:
```bash
gh repo create ProjectName --private --source=. --remote=origin --push
```

2. Инициализация Git:
```bash
git init
git branch -M main
git add .
git commit -m "Initial project"
git push -u origin main
```

3. Создать ветку develop:
```bash
git checkout -b develop
git add poetry.lock
git commit -m "Develop branch init"
git push -u origin develop
```

4. Создать `.gitignore` с шаблоном Python:
https://github.com/github/gitignore/blob/main/Python.gitignore

---

## **9. Рекомендуемая структура папок Django**

```
ProjectName/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
│
├── tests/
├── static/
├── templates/
├── locale/
│
├── manage.py
├── pyproject.toml
├── poetry.lock
├── .flake8
├── .gitignore
├── pytest.ini
└── .env
```

---

✅ **Проверка:**

- `.env` и секреты подключены безопасно.
- PostgreSQL подключается после создания проекта.
- Линтеры и тесты настроены.
- GitHub приватный репозиторий с ветками `main` и `develop`.
- Структура проекта готова к масштабированию.

