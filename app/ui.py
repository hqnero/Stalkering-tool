import os
import shutil
import sys
from typing import Iterable


CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"


def enable_color() -> None:
    if sys.stdout.isatty() and os.name == "nt":
        os.system("")


def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def width() -> int:
    return max(54, min(shutil.get_terminal_size((80, 24)).columns, 100))


def rule(char: str = "-", title: str = "") -> str:
    total = width()
    if not title:
        return char * total
    text = f" {title} "
    return char * 3 + text + char * max(3, total - len(text) - 6)


def banner() -> None:
    w = width()
    title = "STALKER TOOL"
    subtitle = "Console Intelligence Center"
    print(f"{CYAN}{BOLD}")
    print("*" * w)
    print(title.center(w))
    print(subtitle.center(w))
    print("*" * w)
    print(RESET)


def menu(title: str, options: Iterable[tuple[str, str]]) -> str:
    print(f"\n{BOLD}{CYAN}{rule('=', title)}{RESET}")
    for key, label in options:
        print(f"{YELLOW}{key}{RESET}  {label}")
    print(f"{CYAN}{rule('-')}{RESET}")
    return input(f"{GREEN}> {RESET}").strip()


def pause() -> None:
    input(f"\n{CYAN}Press Enter to continue...{RESET}")


def success(message: str) -> None:
    print(f"{GREEN}[OK]{RESET} {message}")


def warning(message: str) -> None:
    print(f"{YELLOW}[INFO]{RESET} {message}")


def error(message: str) -> None:
    print(f"{RED}[ERROR]{RESET} {message}")
