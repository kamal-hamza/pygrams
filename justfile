install PACKAGE:
    uv pip install {{PACKAGE}}
    uv pip freeze > requirements.txt

dev:
    python src/main.py