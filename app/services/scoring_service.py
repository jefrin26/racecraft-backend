from typing import List, Dict, Any
from app.models.telemetry import DriverTelemetry
from app.models.results import ChampionshipResult
from app.championships.recovery_agent import RecoveryAgentChampionship

class ScoringService:
    """Orchestrates scoring for all championships"""
    
    def __init__(self):
        self.championships = {
            "recovery-agent": RecoveryAgentChampionship()
        }
    
    def calculate_championship(self, championship_name: str, drivers: List[DriverTelemetry]) -> List[ChampionshipResult]:
        """Calculate results for a specific championship"""
        
        if championship_name not in self.championships:
            raise ValueError(f"Unknown championship: {championship_name}")
        
        championship = self.championships[championship_name]
        
        # Calculate raw scores for all drivers
        raw_scores = []
        all_metrics = []
        
        for driver in drivers:
            score = championship.calculate_driver_score(driver, drivers)
            metrics = championship.extract_metrics(driver, drivers)
            raw_scores.append(score)
            all_metrics.append(metrics)
        
        # Normalize scores (0-100 scale)
        normalized_scores = championship.normalize_score(raw_scores)
        
        # Create results and sort by score
        results = []
        for i, driver in enumerate(drivers):
            results.append(ChampionshipResult(
                driver_id=driver.driver_id,
                driver_name=driver.driver_name,
                team_name=driver.team_name,
                score=normalized_scores[i],
                rank=0,
                metrics=all_metrics[i]
            ))
        
        # Sort by score (descending) and assign ranks
        results.sort(key=lambda x: x.score, reverse=True)
        for rank, result in enumerate(results, 1):
            result.rank = rank
        
        return results
