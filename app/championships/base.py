from abc import ABC, abstractmethod
from typing import List, Dict, Any
from app.models.telemetry import DriverTelemetry

class BaseChampionship(ABC):
    """Base class for all championships"""
    
    def __init__(self, name: str, weights: Dict[str, float]):
        self.name = name
        self.weights = weights
    
    @abstractmethod
    def calculate_driver_score(self, driver: DriverTelemetry, all_drivers: List[DriverTelemetry]) -> float:
        """Calculate score for a single driver (0-100)"""
        pass
    
    @abstractmethod
    def extract_metrics(self, driver: DriverTelemetry, all_drivers: List[DriverTelemetry]) -> Dict[str, float]:
        """Extract championship-specific metrics"""
        pass
    
    def normalize_score(self, scores: List[float]) -> List[float]:
        """Normalize scores to 0-100 range"""
        if not scores or max(scores) == min(scores):
            return [50.0] * len(scores)
        
        min_score = min(scores)
        max_score = max(scores)
        
        normalized = []
        for score in scores:
            if max_score == min_score:
                norm = 50.0
            else:
                norm = (score - min_score) / (max_score - min_score) * 100
            normalized.append(round(max(0, min(100, norm)), 1))
        
        return normalized
