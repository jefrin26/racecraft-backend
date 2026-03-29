from fastapi import FastAPI, HTTPException
from datetime import datetime
from typing import List
from app.services.scoring_service import ScoringService
from app.models.results import APIResponse, ChampionshipResult
from app.models.telemetry import DriverTelemetry, LapData, TyreCompound

app = FastAPI(title="RaceCraft API", version="1.0.0")
scoring_service = ScoringService()

# Sample data for testing (will be replaced with real data loader in Phase 2)
def get_sample_drivers() -> List[DriverTelemetry]:
    """Create sample driver data for testing"""
    drivers = []
    
    # Driver 1: Great recovery (gained 8 positions)
    drivers.append(DriverTelemetry(
        driver_id="VER", driver_name="Max Verstappen", team_name="Red Bull",
        car_number=1, grid_position=10, final_position=2,
        laps=[], dnf=False
    ))
    
    # Driver 2: Good recovery (gained 5 positions)
    drivers.append(DriverTelemetry(
        driver_id="PER", driver_name="Sergio Perez", team_name="Red Bull",
        car_number=11, grid_position=12, final_position=7,
        laps=[], dnf=False
    ))
    
    # Driver 3: Poor recovery (lost 3 positions)
    drivers.append(DriverTelemetry(
        driver_id="HAM", driver_name="Lewis Hamilton", team_name="Mercedes",
        car_number=44, grid_position=3, final_position=6,
        laps=[], dnf=False
    ))
    
    # Driver 4: DNF (should rank lowest)
    drivers.append(DriverTelemetry(
        driver_id="LEC", driver_name="Charles Leclerc", team_name="Ferrari",
        car_number=16, grid_position=2, final_position=20,
        laps=[], dnf=True
    ))
    
    return drivers

@app.get("/")
async def root():
    return {"message": "RaceCraft API is running", "version": "1.0.0"}

@app.get("/api/v1/championship/{championship_name}")
async def get_championship_results(championship_name: str):
    """Get championship results for a race"""
    
    # Get sample data (Phase 2 will replace with real data loader)
    drivers = get_sample_drivers()
    
    try:
        results = scoring_service.calculate_championship(championship_name, drivers)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    response = APIResponse(
        championship=championship_name,
        race="Sample Race (Phase 1)",
        timestamp=datetime.now().isoformat(),
        results=results
    )
    
    return response

@app.get("/api/v1/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

# This part is only needed if running with `python main.py`
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
