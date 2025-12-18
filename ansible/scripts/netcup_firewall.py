#!/usr/bin/env python3
import os
import sys
import requests
import json

# Load environment variables (Docker/Ansible should pass them or we read .env locally)
# For simplicity, we assume they are in environment variables
API_KEY = os.environ.get("VPS_API_KEY")
API_PASSWORD = os.environ.get("VPS_API_PASSWORD")

# Placeholder URL - User needs to update this from SCP Docs
API_URL = "https://www.servercontrolpanel.de/SCP/API" 

def log(msg):
    print(f"[Netcup Firewall] {msg}")

def configure_firewall():
    if not API_KEY:
        log("Error: VPS_API_KEY is missing.")
        sys.exit(1)
    
    if not API_PASSWORD:
        log("Warning: VPS_API_PASSWORD is missing. Authentication might fail if required.")

    log(f"Configuring firewall for key ending in ...{API_KEY[-5:]}")
    
    # Define our desired rules
    rules = [
        {"protocol": "tcp", "port": 22, "action": "allow", "comment": "Ansible: SSH"},
        {"protocol": "tcp", "port": 80, "action": "allow", "comment": "Ansible: HTTP"},
        {"protocol": "tcp", "port": 443, "action": "allow", "comment": "Ansible: HTTPS"},
        {"protocol": "tcp", "port": 3000, "action": "allow", "comment": "Ansible: Grafana"},
        # Default deny is usually implicit in 'exclusive' firewall modes, 
        # or we add a deny-all at the end. Netcup firewall is stateful usually.
    ]

    # TODO: Authenticate and Apply Rules
    # Since specific endpoint docs are internal to SCP, this section is a placeholder.
    # Implementation logic would look like:
    # session_id = login(API_KEY, API_PASSWORD)
    # current_rules = get_rules(session_id)
    # update_rules(session_id, rules)
    
    log(f"Would apply {len(rules)} rules to {API_URL}")
    log("Please update this script with the correct API endpoint and payload structure from SCP Docs.")

if __name__ == "__main__":
    configure_firewall()
