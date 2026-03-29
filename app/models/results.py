from dataclasses import dataclass
from typing import Optional

@dataclass
class ChampionshipResult:
    driver_id: str
    driver_name: str
    team_name: str
    score: float
    rank: int
    metrics: dict
    
@dataclass
class APIResponse:
    championship: str
    race: str
    timestamp: str
    results: list[ChampionshipResult]
