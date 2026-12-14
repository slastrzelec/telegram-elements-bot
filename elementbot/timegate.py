"""Bramka czasu: publikuj przy pierwszym uruchomieniu danego dnia (czas warszawski), o dowolnej porze.

Harmonogram GitHub Actions bywa opóźniany o wiele godzin albo pomija
uruchomienia, więc workflow ma kilka wyzwalaczy w ciągu dnia (UTC), a bramka
zapewnia jedną publikację na dobę: pierwsze uruchomienie danego dnia publikuje,
kolejne widzą wpis z dzisiejszą datą i kończą bez publikacji.
"""
from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

from .state import published_dates

TZ = ZoneInfo("Europe/Warsaw")
START_HOUR = 0
END_HOUR = 24  # wyłącznie (brak ograniczenia pory dnia)


def local_date(now: datetime) -> str:
    return now.astimezone(TZ).date().isoformat()


def should_publish_now(now: datetime, data: dict) -> bool:
    local = now.astimezone(TZ)
    if not (START_HOUR <= local.hour < END_HOUR):
        return False
    return local.date().isoformat() not in published_dates(data)
