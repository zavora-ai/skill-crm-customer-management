# Customer 360 Report Template

Use this exact structure when presenting customer lookup results.

---

## {contact_name} — {company_name}

**Title:** {title} | **Email:** {email} | **Phone:** {phone}

### Company
| Field | Value |
|-------|-------|
| Company | {company_name} |
| Industry | {industry} |
| Size | {employee_count} employees |
| Website | {website} |

### Active Deals

| Deal | Stage | Value | Close Date | Owner |
|------|-------|-------|------------|-------|
| {deal_name} | {stage} | ${value} | {close_date} | {owner} |

**Total pipeline value:** ${total_value}

### Recent Activity

| Date | Type | Subject |
|------|------|---------|
| {date} | {type_emoji} {type} | {subject} |

{type_emoji mapping: call=📞, email=✉️, meeting=🤝, task=✅, note=📝}

**Last engagement:** {last_activity_date} ({days_ago} days ago)

{if days_ago > 30: "⚠️ No recent engagement — consider reaching out"}
{if days_ago > 60: "🚨 Customer at risk — no contact in 60+ days"}

### Notes (Recent)

> {note_content} — {note_date}

---

*Generated from mcp-crm | {timestamp}*
