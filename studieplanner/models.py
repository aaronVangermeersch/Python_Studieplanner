"""Domeinklassen van de studieplanner."""

from dataclasses import dataclass


@dataclass
class Vak:
    """Een vak waarvoor je taken bijhoudt."""

    id: int
    naam: str


@dataclass
class Taak:
    """Een taak die bij één vak hoort."""

    id: int
    vak_id: int
    titel: str
    deadline: str  # JJJJ-MM-DD: als tekst sorteert dit vanzelf op datum
    geschatte_uren: float
    status: str
