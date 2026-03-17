from fastapi import APIRouter, HTTPException, Depends
from core.security import get_current_user   # 👈 IMPORTANT

router = APIRouter()

@router.get("/analyze/{sector}")
async def analyze(
    sector: str,
    user: str = Depends(get_current_user)   # 👈 THIS LINE BRINGS BACK AUTH
):

    if not sector or len(sector.strip()) < 3:
        raise HTTPException(
            status_code=400,
            detail="Sector must be at least 3 characters long"
        )

    sector = sector.lower().strip()

    analysis = f"""
##  Market Overview
The {sector} sector in India is growing steadily with strong domestic demand.

##  Key Trends
- Government support
- Increasing investments
- Rising global demand

##  Trade Opportunities
- Short-term: Momentum-based trades
- Medium-term: Policy-driven growth
- Long-term: Structural expansion

##  Risk Factors
- Regulatory changes
- Global slowdown

##  Notable Companies
- Sun Pharma
- Dr. Reddy’s Laboratories
- Cipla

## 📌 Final Verdict
HOLD with positive outlook
"""

    return {
        "sector": sector,
        "report": f"# 📊 Market Analysis Report: {sector.title()} (India)\n\n{analysis}",
        "meta": {
            "cached": False,
            "user": user   # 👈 real user now
        }
    }