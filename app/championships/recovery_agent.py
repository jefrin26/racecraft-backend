from typing import List, Dict, Any
from app.championships.base import BaseChampionship
from app.models.telemetry import DriverTelemetry
from config import config

class RecoveryAgentChampionship(BaseChampionship):
    """Recovery Agent Championship - Measures ability to gain positions"""
    
    def __init__(self):
        super().__init__("Recovery Agent", config.RECOVERY_WEIGHTS)
    
    def extract_metrics(self, driver: DriverTelemetry, all_drivers: List[DriverTelemetry]) -> Dict[str, float]:
        """Extract recovery-specific metrics"""
        
        # 1. Net Position Gain
        net_gain = driver.position_gained
        max_possible_gain = len(all_drivers) - 1
        net_gain_score = (net_gain / max_possible_gain * 100) if max_possible_gain > 0 else 0
        
        # 2. Mid-Race Recovery (simplified for Phase 1)
        recovery_score = self._calculate_recovery_score(driver, all_drivers)
        
        # 3. Consistency Score (simplified)
        consistency_score = self._calculate_consistency(driver)
        
        return {
            "net_gain": net_gain_score,
            "mid_race_recovery": recovery_score,
            "consistency": consistency_score,
            "raw_net_gain": net_gain,
            "positions_gained": net_gain
        }
    
    def calculate_driver_score(self, driver: DriverTelemetry, all_drivers: List[DriverTelemetry]) -> float:
        """Calculate final recovery score"""
        metrics = self.extract_metrics(driver, all_drivers)
        
        raw_score = (
            metrics["net_gain"] * self.weights["net_gain"] +
            metrics["mid_race_recovery"] * self.weights["mid_race_recovery"] +
            metrics["consistency"] * self.weights["consistency"]
        )
        
        return round(raw_score, 1)
    
    def _calculate_recovery_score(self, driver: DriverTelemetry, all_drivers: List[DriverTelemetry]) -> float:
        """Calculate mid-race recovery ability"""
        max_gain = len(all_drivers) - 1
        if max_gain == 0:
            return 50.0
        
        gain_percentage = driver.position_gained / max_gain
        return gain_percentage * 100
    
    def _calculate_consistency(self, driver: DriverTelemetry) -> float:
        """Calculate consistency of forward progress"""
        # Phase 1: Placeholder - always returns 50
        return 50.0
