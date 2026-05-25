# Pipeline Review Report Template

Use this exact structure when presenting pipeline health reviews.

---

## Pipeline Review: {pipeline_name}

**Date:** {today} | **Total Value:** ${total_value} | **Deals:** {total_count}

### Stage Breakdown

| Stage | Deals | Value | Avg Deal | Weighted |
|-------|-------|-------|----------|----------|
| {stage_name} | {count} | ${value} | ${avg} | ${weighted_value} |

**Weighted forecast:** ${sum_of_weighted_values}

{weighted = value × probability. Probabilities: Lead=10%, Qualification=25%, Proposal=50%, Negotiation=75%, Closed Won=100%}

### Pipeline Health Indicators

- **Velocity:** {avg_days_in_pipeline} days average time to close
- **Conversion:** {win_rate}% win rate (Closed Won / Total Closed)
- **Coverage:** {pipeline_value / quota}x quota coverage

### ⚠️ At-Risk Deals (No activity in 14+ days)

| Deal | Stage | Value | Last Activity | Days Stale | Owner |
|------|-------|-------|---------------|------------|-------|
| {deal_name} | {stage} | ${value} | {last_date} | {days} | {owner} |

### Recommended Actions

1. **{deal_name}:** {specific_action} — {reason}
2. **{deal_name}:** {specific_action} — {reason}
3. **{deal_name}:** {specific_action} — {reason}

### Stage Movement This Period

- ✅ Moved forward: {count_forward} deals (${value_forward})
- ⬅️ Moved backward: {count_backward} deals (${value_backward})
- 🎉 Closed Won: {count_won} deals (${value_won})
- ❌ Closed Lost: {count_lost} deals (${value_lost})

---

*Generated from mcp-crm | {timestamp}*
