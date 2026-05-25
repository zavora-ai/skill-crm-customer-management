# CRM Skill Examples

Real-world scenarios showing how users interact with this skill and the expected behavior.

## Example 1: "What's the status of our deal with Acme?"

**User says:** "What's the status of our deal with Acme Corp?"

**Skill routes to:** WORKFLOW 2a (Check deal status)

**Tool calls:**
```
1. search_deals(query: "Acme") 
   → [{id: "d_456", name: "Acme Corp Enterprise", stage: "Negotiation", value: 75000}]

2. get_deal(id: "d_456")
   → {stage: "Negotiation", value: 75000, currency: "USD", expected_close: "2025-02-28", owner: "Sarah K."}

3. list_deal_contacts(deal_id: "d_456")
   → [{name: "John Smith", role: "Decision Maker"}, {name: "Lisa Chen", role: "Technical Evaluator"}]

4. list_activities(record_id: "d_456", limit: 5)
   → [{type: "meeting", subject: "Pricing review", date: "2025-01-15"}, ...]
```

**Response:**
```
## Acme Corp Enterprise Deal

**Stage:** Negotiation | **Value:** $75,000 | **Close Date:** Feb 28, 2025
**Owner:** Sarah K.

**Contacts:**
- John Smith (Decision Maker)
- Lisa Chen (Technical Evaluator)

**Recent Activity:**
- Jan 15: Meeting — Pricing review
- Jan 10: Email — Sent revised proposal
- Jan 5: Call — Technical Q&A with Lisa

**Status:** Active, last engagement 3 days ago ✅
```

## Example 2: "Log my call with John from Acme"

**User says:** "I just had a call with John Smith from Acme. We discussed the contract terms and he's going to review with his legal team. Follow up next week."

**Skill routes to:** WORKFLOW 3 (Activity Logging)

**Tool calls:**
```
1. search_contacts(query: "John Smith Acme")
   → [{id: "c_123", name: "John Smith", company: "Acme Corp"}]

2. create_activity(
     type: "call",
     subject: "Contract terms discussion",
     description: "Discussed contract terms. John will review with legal team. Follow up next week.",
     record_id: "c_123",
     date: "2025-01-18T14:00:00Z"
   )

3. create_note(
     record_id: "c_123",
     content: "Call 1/18: Contract terms discussed. John reviewing with legal. Action: Follow up by 1/25."
   )

4. create_activity(
     type: "task",
     subject: "Follow up with John Smith re: contract review",
     record_id: "c_123",
     due_date: "2025-01-25"
   )
```

**Response:**
```
✅ Logged call with John Smith (Acme Corp):
- Subject: Contract terms discussion
- Outcome: John reviewing with legal team
- Follow-up task created for Jan 25

Would you like me to schedule a calendar reminder or send John a follow-up email summarizing the discussion?
```

## Example 3: "Onboard TechStart Inc as a new customer"

**User says:** "I need to onboard a new customer. Company: TechStart Inc. Contact: Maria Garcia, CTO, maria@techstart.io. They want our Pro plan, $2,000/month."

**Skill routes to:** WORKFLOW 4 (Customer Onboarding)

**Tool calls:**
```
1. search_contacts(query: "maria@techstart.io")
   → [] (no duplicates)

2. search_companies(query: "TechStart")
   → [] (no duplicates)

3. create_company(name: "TechStart Inc", domain: "techstart.io")
   → {id: "co_789"}

4. create_contact(
     name: "Maria Garcia",
     email: "maria@techstart.io",
     title: "CTO",
     company_id: "co_789"
   )
   → {id: "c_456"}

5. associate_contact_company(contact_id: "c_456", company_id: "co_789")

6. create_deal(
     name: "TechStart Inc - Pro Plan",
     stage: "Closed Won",
     value: 24000,  # $2000/mo × 12
     currency: "USD"
   )
   → {id: "d_new"}

7. associate_deal_contact(deal_id: "d_new", contact_id: "c_456")

8. create_activity(
     type: "note",
     subject: "Customer Onboarded",
     description: "New customer: TechStart Inc. Contact: Maria Garcia (CTO). Plan: Pro ($2,000/mo). Source: [ask user].",
     record_id: "c_456"
   )
```

**Response:**
```
✅ Customer onboarded successfully:

**Company:** TechStart Inc (techstart.io)
**Contact:** Maria Garcia, CTO — maria@techstart.io
**Deal:** TechStart Inc - Pro Plan — $24,000/year (Closed Won)

All records linked. Would you like me to:
1. Send a welcome email to Maria?
2. Schedule a kickoff meeting?
3. Notify the team in Slack?
```

## Example 4: "How's our pipeline looking?"

**User says:** "Give me a pipeline review"

**Skill routes to:** WORKFLOW 5 (Pipeline Review)

**Response uses:** `assets/pipeline-review-report.md` template

## Example 5: Edge Case — Duplicate Detected

**User says:** "Add John Smith from Acme as a new contact"

**Tool calls:**
```
1. search_contacts(query: "John Smith Acme")
   → [{id: "c_123", name: "John Smith", email: "john@acme.com", company: "Acme Corp"}]
```

**Response:**
```
⚠️ A contact matching "John Smith" at Acme already exists:

**Existing record:**
- Name: John Smith
- Email: john@acme.com
- Company: Acme Corp
- Title: VP Engineering

Would you like me to:
1. Update this existing contact with new information?
2. Create a separate contact (different John Smith)?
3. Show me the full record details?
```
