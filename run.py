"""Punto de entrada para desarrollo: python run.py"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(threaded=True, debug=False, use_reloader=False)
