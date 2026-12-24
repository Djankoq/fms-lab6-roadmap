"""Контроллер анкетирования: принимает запрос и передаёт его сервису."""

from __future__ import annotations

from typing import Any

from services.questionnaire_service import СервисАнкетирования


class АнкетаКонтроллер:
    def __init__(self, сервис: СервисАнкетирования) -> None:
        self.сервис = сервис

    def начатьАнкетирование(self, данные: dict[str, Any]) -> dict[str, Any]:
        return self.сервис.создатьАнкету(данные)

    def предоставитьСведения(self, идентификатор: str, данные: dict[str, Any]) -> dict[str, Any]:
        return self.сервис.обработатьСведения(идентификатор, данные)
