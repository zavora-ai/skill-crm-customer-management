# CRM Tool Sequences Reference

Exact tool call patterns for common CRM operations. Use these as recipes — follow the sequence, handle errors at each step.

## Tool Inventory (mcp-crm server)

| Tool | Risk | Approval | Purpose |
|------|------|----------|---------|
| `search_contacts` | read | no | Find contacts by name/email/query |
| `get_contact` | read | no | Get full contact by ID |
| `create_contact` | write | no | Create new contact |
| `update_contact` | write | no | Update existing contact |
| `delete_contact` | destructive | **yes** | Delete contact (requires approval) |
| `list_companies` | read | no | List all companies |
| `get_company` | read | no | Get company by ID |
| `create_company` | write | no | Create new company |
| `update_company` | write | no | Update company |
| `search_companies` | read | no | Search by name/domain |
| `list_deals` | read | no | List all deals |
| `get_deal` | read | no | Get deal with stage/value |
| `create_deal` | write | no | Create new deal |
| `update_deal` | write | no | Update deal fields |
| `move_deal_stage` | write | no | Change deal pipeline stage |
| `search_deals` | read | no | Search by name/stage/value |
| `delete_deal` | destructive | **yes** | Delete deal (requires approval) |
| `list_activities` | read | no | List activities for a record |
| `create_activity` | write | no | Log activity (call/email/meeting) |
| `update_activity` | write | no | Update activity (mark done, etc.) |
| `list_pipelines` | read | no | List pipelines and stages |
| `get_pipeline_summary` | read | no | Pipeline metrics per stage |
| `list_notes` | read | no | Notes on a record |
| `create_note` | write | no | Add note to record |
| `associate_contact_company` | write | no | Link contact ↔ company |
| `associate_deal_contact` | write | no | Link deal ↔ contact |
| `list_deal_contacts` | read | no | Contacts on a deal |

## Sequence: Full Customer Lookup (5 calls)

```
1. search_contacts(query: "john@acme.com")
   → Returns: [{id: "c_123", name: "John Smith", company_id: "co_456"}]
   
2. get_contact(id: "c_123")
   → Returns: Full contact with phone, title, address, custom fields
   
3. get_company(id: "co_456")
   → Returns: Company name, industry, size, website, revenue
   
4. search_deals(query: "c_123")  # or filter by contact
   → Returns: [{id: "d_789", name: "Acme Enterprise", stage: "Proposal", value: 50000}]
   
5. list_activities(record_id: "c_123", limit: 10)
   → Returns: Recent calls, emails, meetings sorted by date desc
```

## Sequence: Create Deal with Full Associations (5 calls)

```
1. search_contacts(query: "buyer email or name")
   → Verify contact exists, get contact_id
   → If not found: STOP, ask user or create contact first

2. search_companies(query: "company name")
   → Get company_id for the deal
   
3. create_deal(
     name: "Deal Name - Company",
     stage: "Qualification",  # Always start at first stage
     value: 50000,
     currency: "USD",
     expected_close: "2025-03-15",
     owner: "current_user"
   )
   → Returns: {id: "d_new_123"}

4. associate_deal_contact(deal_id: "d_new_123", contact_id: "c_123")
   → Links the deal to the primary contact

5. create_activity(
     type: "note",
     subject: "Deal Created",
     description: "Created deal for [reason]. Source: [source].",
     record_id: "d_new_123"
   )
   → Audit trail for deal creation
```

## Sequence: Move Deal Stage (4 calls)

```
1. get_deal(id: "d_789")
   → Verify current stage, confirm deal exists
   → Current: "Qualification"

2. list_pipelines()
   → Get valid stages: ["Lead", "Qualification", "Proposal", "Negotiation", "Closed Won", "Closed Lost"]
   → Verify target stage is valid and forward (not backward without confirmation)

3. move_deal_stage(id: "d_789", stage: "Proposal")
   → Returns: updated deal with new stage

4. create_note(
     record_id: "d_789",
     content: "Moved from Qualification → Proposal. Reason: [user's reason]"
   )
   → Audit trail
```

## Sequence: Pipeline Health Check (3-4 calls)

```
1. list_pipelines()
   → Get pipeline IDs and stage definitions

2. get_pipeline_summary(pipeline_id: "default")
   → Returns: {stages: [{name: "Lead", count: 12, value: 120000}, ...], total_value: 500000}

3. search_deals(filter: "no_activity_days > 14")
   → Returns stalled deals needing attention

4. For each stalled deal (top 3):
   list_activities(record_id: deal_id, limit: 1)
   → Get last activity date to confirm staleness
```

## Error Handling Patterns

### Contact Not Found
```
search_contacts(query: "user input") → empty results
→ Try: search by email domain, company name, or partial name
→ If still empty: Ask user for more identifiers
→ Never create without explicit user instruction
```

### Duplicate Detection
```
search_contacts(query: "new contact email") → results found
→ Present existing record to user
→ Ask: "This contact already exists. Update existing or create new?"
→ If update: update_contact(id, new_fields)
→ If new: create_contact() with disambiguation note
```

### Stage Move Validation
```
get_deal() → current_stage = "Proposal"
User wants: move to "Lead" (backward!)
→ Flag: "Moving backward from Proposal to Lead. Are you sure?"
→ Only proceed with explicit confirmation
→ Always log reason in note
```
