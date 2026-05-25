#!/usr/bin/env python3
"""
CRM Data Validation Script
Run before creating/updating contacts to ensure data quality.
Usage: python validate_contact.py '{"email": "x@y.com", "name": "John", "phone": "+1234"}'
"""
import json
import re
import sys

def validate_email(email: str) -> tuple[bool, str]:
    if not email:
        return False, "Email is required"
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return False, f"Invalid email format: {email}"
    return True, "OK"

def validate_phone(phone: str) -> tuple[bool, str]:
    if not phone:
        return True, "OK (optional)"
    cleaned = re.sub(r'[\s\-\(\)]', '', phone)
    if not re.match(r'^\+?[0-9]{7,15}$', cleaned):
        return False, f"Invalid phone format: {phone}"
    return True, "OK"

def validate_name(name: str) -> tuple[bool, str]:
    if not name or len(name.strip()) < 2:
        return False, "Name must be at least 2 characters"
    if len(name) > 100:
        return False, "Name too long (max 100 chars)"
    return True, "OK"

def validate_contact(data: dict) -> dict:
    results = {"valid": True, "errors": [], "warnings": []}
    
    # Required fields
    for field, validator in [("name", validate_name), ("email", validate_email)]:
        if field in data:
            ok, msg = validator(data[field])
            if not ok:
                results["valid"] = False
                results["errors"].append(f"{field}: {msg}")
        else:
            results["valid"] = False
            results["errors"].append(f"{field}: Required field missing")
    
    # Optional fields
    if "phone" in data:
        ok, msg = validate_phone(data["phone"])
        if not ok:
            results["warnings"].append(f"phone: {msg}")
    
    # Business rules
    if "email" in data and data["email"]:
        domain = data["email"].split("@")[1] if "@" in data["email"] else ""
        free_domains = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com"]
        if domain in free_domains:
            results["warnings"].append(f"Personal email domain ({domain}) — consider using business email")
    
    return results

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_contact.py '{\"email\": \"...\", \"name\": \"...\"}'")
        sys.exit(1)
    
    data = json.loads(sys.argv[1])
    result = validate_contact(data)
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["valid"] else 1)
