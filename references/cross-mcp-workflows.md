# Cross-MCP Workflows

How the CRM skill orchestrates with other MCP servers for end-to-end business workflows.

## CRM + Email (mcp-email)

### After logging a call → Send follow-up email
```
CRM: create_activity(type: "call", subject: "Discovery call with John")
CRM: create_note(content: "Discussed pricing. John wants proposal by Friday.")
EMAIL: email_send(
  to: "john@acme.com",
  subject: "Great speaking with you - next steps",
  body: "Hi John, thanks for the call today. As discussed, I'll send the proposal by Friday..."
)
CRM: create_activity(type: "email", subject: "Follow-up sent after discovery call")
```

### After deal moves to "Proposal" → Send proposal email
```
CRM: move_deal_stage(id: deal_id, stage: "Proposal")
CRM: create_note(content: "Sending proposal document")
EMAIL: email_send(to: contact_email, subject: "Proposal for [Deal Name]", body: "...")
CRM: create_activity(type: "email", subject: "Proposal sent")
```

## CRM + Calendar (mcp-calendar)

### After qualifying a lead → Schedule discovery meeting
```
CRM: move_deal_stage(id: deal_id, stage: "Qualification")
CALENDAR: calendar_check_availability(attendees: [rep_email, contact_email], duration: 30)
CALENDAR: calendar_create_event(
  title: "Discovery Call - [Contact] / [Company]",
  attendees: [rep_email, contact_email],
  duration: 30,
  description: "Qualification meeting for [Deal Name]"
)
CRM: create_activity(type: "meeting", subject: "Discovery meeting scheduled for [date]")
```

### Pipeline review reveals stalled deal → Schedule check-in
```
CRM: search_deals(filter: "no_activity > 14 days") → stalled_deal
CRM: list_deal_contacts(deal_id) → contact
CALENDAR: calendar_create_event(
  title: "Check-in: [Deal Name]",
  attendees: [owner_email, contact_email],
  duration: 15
)
CRM: create_activity(type: "task", subject: "Check-in scheduled for stalled deal")
```

## CRM + Slack (mcp-slack)

### Deal moves to "Closed Won" → Celebrate in team channel
```
CRM: move_deal_stage(id: deal_id, stage: "Closed Won")
CRM: get_deal(id: deal_id) → {name, value, owner}
SLACK: slack_send_message(
  channel: "#sales-wins",
  text: "🎉 Deal closed! [Deal Name] - $[value] by [owner]. Congrats!"
)
CRM: create_note(content: "Deal closed. Team notified in #sales-wins.")
```

### Deal at risk → Alert account owner
```
CRM: search_deals(filter: "no_activity > 21 days, stage != Closed")
CRM: get_deal(id) → {owner_email}
SLACK: slack_send_message(
  channel: "@owner",
  text: "⚠️ Deal [name] has had no activity for 21 days. Current stage: [stage]. Please review."
)
```

## CRM + Notifications (mcp-notifications)

### New deal created → Notify assigned owner
```
CRM: create_deal(...) → {id, owner}
NOTIFICATIONS: notification_send(
  recipient: owner_id,
  channel: "push",
  title: "New deal assigned",
  body: "[Deal Name] - $[value] from [Company]"
)
```

### SLA breach on deal response time
```
CRM: search_deals(filter: "created > 24h ago AND no_activity")
NOTIFICATIONS: notification_send(
  recipient: owner_id,
  channel: "push",
  title: "⚠️ SLA: No response on new deal",
  body: "[Deal Name] created 24h ago with no activity. Please respond."
)
```

## Multi-MCP Orchestration: Full Customer Onboarding

The complete onboarding flow using 4 MCP servers:

```
Step 1 (CRM): search_contacts → verify no duplicate
Step 2 (CRM): create_company → set up company record
Step 3 (CRM): create_contact → create contact
Step 4 (CRM): associate_contact_company → link them
Step 5 (CRM): create_deal → initial opportunity
Step 6 (CRM): associate_deal_contact → link deal
Step 7 (EMAIL): email_send → welcome email to customer
Step 8 (CALENDAR): calendar_create_event → schedule kickoff meeting
Step 9 (SLACK): slack_send_message → notify team of new customer
Step 10 (CRM): create_activity → log "Customer Onboarded" with all context
```

Total: 10 tool calls across 4 MCP servers for a complete onboarding.
