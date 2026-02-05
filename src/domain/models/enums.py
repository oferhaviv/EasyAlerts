from enum import Enum


class Direction(str, Enum):
    ABOVE = "ABOVE"
    BELOW = "BELOW"


class AlertStatus(str, Enum):
    OPEN = "OPEN"
    TRIGGERED = "TRIGGERED"
    CANCELED = "CANCELED"


class Channel(str, Enum):
    telegram = "telegram"
    whatsapp = "whatsapp"
    discord = "discord"
