#!/usr/bin/env python3
"""
Pipeline Health Scorer
Calculates weighted pipeline value and identifies at-risk deals.
Usage: python score_pipeline.py '{"deals": [...], "stages": [...]}'
"""
import json
import sys
from datetime import datetime, timedelta

# Default stage probabilities (customize per org)
STAGE_PROBABILITIES = {
    "lead": 0.10,
    "qualification": 0.25,
    "proposal": 0.50,
    "negotiation": 0.75,
    "closed won": 1.00,
    "closed lost": 0.00,
}

STALE_THRESHOLD_DAYS = 14
AT_RISK_THRESHOLD_DAYS = 21

def score_pipeline(data: dict) -> dict:
    deals = data.get("deals", [])
    today = datetime.now()
    
    result = {
        "total_value": 0,
        "weighted_value": 0,
        "deal_count": len(deals),
        "stage_breakdown": {},
        "at_risk": [],
        "stale": [],
        "health_score": 0,
    }
    
    for deal in deals:
        value = deal.get("value", 0)
        stage = deal.get("stage", "").lower()
        last_activity = deal.get("last_activity_date")
        
        # Stage breakdown
        if stage not in result["stage_breakdown"]:
            result["stage_breakdown"][stage] = {"count": 0, "value": 0, "weighted": 0}
        
        probability = STAGE_PROBABILITIES.get(stage, 0.25)
        weighted = value * probability
        
        result["total_value"] += value
        result["weighted_value"] += weighted
        result["stage_breakdown"][stage]["count"] += 1
        result["stage_breakdown"][stage]["value"] += value
        result["stage_breakdown"][stage]["weighted"] += weighted
        
        # Staleness check
        if last_activity and stage not in ("closed won", "closed lost"):
            last_date = datetime.fromisoformat(last_activity.replace("Z", "+00:00")).replace(tzinfo=None)
            days_stale = (today - last_date).days
            
            if days_stale >= AT_RISK_THRESHOLD_DAYS:
                result["at_risk"].append({
                    "name": deal.get("name"),
                    "stage": stage,
                    "value": value,
                    "days_stale": days_stale,
                    "owner": deal.get("owner"),
                })
            elif days_stale >= STALE_THRESHOLD_DAYS:
                result["stale"].append({
                    "name": deal.get("name"),
                    "stage": stage,
                    "value": value,
                    "days_stale": days_stale,
                })
    
    # Health score (0-100)
    if result["deal_count"] > 0:
        active_ratio = 1 - (len(result["at_risk"]) / result["deal_count"])
        coverage_score = min(result["weighted_value"] / max(data.get("quota", 100000), 1), 2.0) / 2.0
        result["health_score"] = int((active_ratio * 60 + coverage_score * 40))
    
    return result

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python score_pipeline.py '{\"deals\": [...], \"quota\": 100000}'")
        sys.exit(1)
    
    data = json.loads(sys.argv[1])
    result = score_pipeline(data)
    print(json.dumps(result, indent=2))
