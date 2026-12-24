"""Хранилище анкет: только сохранение и поиск."""

from __future__ import annotations

from domain.entities import Анкета


class ХранилищеАнкет:
    def __init__(self) -> None:
        self.анкеты: dict[str, Анкета] = {}
        self._следующийНомер = 1

    def новыйИдентификатор(self) -> str:
        идентификатор = str(self._следующийНомер)
        self._следующийНомер += 1
        return идентификатор

    def сохранить(self, анкета: Анкета) -> str:
        self.анкеты[анкета.id] = анкета
        return анкета.id

    def получитьПоId(self, идентификатор: str) -> Анкета | None:
        return self.анкеты.get(str(идентификатор))
