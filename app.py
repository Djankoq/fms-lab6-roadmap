"""Сборка объектов сервиса по модели проектирования."""

from __future__ import annotations

from controllers.questionnaire_controller import АнкетаКонтроллер
from controllers.roadmap_controller import ДорожнаяКартаКонтроллер
from repositories.questionnaire_repository import ХранилищеАнкет
from rules.questionnaire_rules import ПравилаАнкетирования
from rules.recommendation_rules import ПравилаРекомендаций
from services.questionnaire_service import СервисАнкетирования
from services.roadmap_service import СервисДорожнойКарты


def создатьПриложение() -> tuple[АнкетаКонтроллер, ДорожнаяКартаКонтроллер]:
    хранилище = ХранилищеАнкет()
    правилаАнкеты = ПравилаАнкетирования()
    правилаРекомендаций = ПравилаРекомендаций()
    сервисАнкет = СервисАнкетирования(хранилище, правилаАнкеты, правилаРекомендаций)
    сервисКарты = СервисДорожнойКарты(хранилище, правилаАнкеты, правилаРекомендаций)
    return АнкетаКонтроллер(сервисАнкет), ДорожнаяКартаКонтроллер(сервисКарты)
