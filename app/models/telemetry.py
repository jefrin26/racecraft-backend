from dataclasses import dataclass
from typing import List, Optional
from enum import Enum

class SessionType(str, Enum):
    PRACTICE = "practice"
    QUALIFYING = "qualifying"
    RACE = "race"

class TyreCompound(str, Enum):
    SOFT = "soft"
    MEDIUM = "medium"
    HARD = "hard"
    WET = "wet"
    INTERMEDIATE = "intermediate"

@dataclass
class LapData:
    lap_number: int
    lap_time_ms: int
    position: int
    tyre_compound: TyreCompound
    tyre_age_laps: int
    is_personal_best: bool = False

@dataclass
class DriverTelemetry:
    driver_id: str
    driver_name: str
    team_name: str
    car_number: int
    grid_position: int
    final_position: int
    laps: List[LapData]
    dnf: bool = False
    penalty_seconds: int = 0
    
    @property
    def total_laps(self) -> int:
        return len(self.laps)
    
    @property
    def best_lap_time(self) -> Optional[int]:
        if not self.laps:
            return None
        return min(l.lap_time_ms for l in self.laps)
    
    @property
    def position_gained(self) -> int:
        """Positive = gained positions, Negative = lost positions"""
        return self.grid_position - self.final_position if not self.dnf else 0
