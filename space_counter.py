#!/usr/bin/env python3
"""Persistent spacebar counter."""

from __future__ import annotations

import argparse
import json
import sys
import termios
import tty
from pathlib import Path


STATE_PATH = Path(__file__).with_name(".counter-state.json")


def load_count() -> int:
    if not STATE_PATH.exists():
        return 0

    try:
        data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return 0

    count = data.get("count", 0)
    return count if isinstance(count, int) and count >= 0 else 0


def save_count(count: int) -> None:
    STATE_PATH.write_text(
        json.dumps({"count": count}, indent=2) + "\n",
        encoding="utf-8",
    )


def reset_count() -> int:
    first = input('Type "reset counter" to continue: ')
    if first != "reset counter":
        print("Reset cancelled.")
        return 1

    second = input('Reconfirm by typing "reset counter to zero": ')
    if second != "reset counter to zero":
        print("Reset cancelled.")
        return 1

    save_count(0)
    print("Counter reset to 0.")
    return 0


def run_counter() -> int:
    if not sys.stdin.isatty():
        print("This script needs an interactive terminal.", file=sys.stderr)
        return 1

    count = load_count()
    print(f"Counter: {count}")
    print("Press Space to increment. Press q or Ctrl-C to quit.")

    old_settings = termios.tcgetattr(sys.stdin)
    try:
        tty.setcbreak(sys.stdin.fileno())
        while True:
            char = sys.stdin.read(1)
            if char == " ":
                count += 1
                save_count(count)
                print(f"\rCounter: {count}", end="", flush=True)
            elif char.lower() == "q":
                print()
                return 0
    except KeyboardInterrupt:
        print()
        return 0
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Count spacebar presses and save the count between runs."
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="reset the saved counter after two exact confirmations",
    )
    args = parser.parse_args()

    if args.reset:
        return reset_count()

    return run_counter()


if __name__ == "__main__":
    raise SystemExit(main())
