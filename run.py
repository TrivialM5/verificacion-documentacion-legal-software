import os

from app import create_app

app = create_app()


def _env_flag(name, default=False):
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


if __name__ == "__main__":
    debug = _env_flag("FLASK_DEBUG", default=False)
    app.run(debug=debug)
