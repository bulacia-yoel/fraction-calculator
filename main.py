"""
Application entry point.

This file starts the Fraction Calculator application.
"""

from views.main_view import MainView


def main():
    """Create and run the main application window."""
    app = MainView()
    app.run()


if __name__ == "__main__":
    main()
