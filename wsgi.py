"""Entry point for gunicorn: `gunicorn wsgi:app`."""
from aee import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
