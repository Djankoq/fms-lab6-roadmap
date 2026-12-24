"""Точка входа консольного сервиса дорожной карты."""

from __future__ import annotations

import sys

from app import создатьПриложение
from console import КонсольноеПриложение


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdin.reconfigure(encoding="utf-8")
    контроллер_анкеты, контроллер_карты = создатьПриложение()
    КонсольноеПриложение(контроллер_анкеты, контроллер_карты).запустить()


if __name__ == "__main__":
    main()
