import sys

from app.menu import run


if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)
