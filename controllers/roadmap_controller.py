"""Контроллер дорожной карты: принимает запрос и передаёт его сервису."""

from __future__ import annotations

from services.roadmap_service import СервисДорожнойКарты


class ДорожнаяКартаКонтроллер:
    def __init__(self, сервис: СервисДорожнойКарты) -> None:
        self.сервис = сервис

    def сформироватьКарту(self, идентификатор: str) -> dict:
        return self.сервис.сформировать(идентификатор)
