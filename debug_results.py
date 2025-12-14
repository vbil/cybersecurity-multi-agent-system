#!/usr/bin/env python3
"""Debug script to check what's in the results"""

import json
from coordinator_langgraph import LangGraphCoordinator

# Initialize
coordinator = LangGraphCoordinator({})
coordinator.start_monitoring()

# Demo data
log_entries = [
    "2024-01-15 10:23:45 Failed password for user admin from 192.168.1.100",
]

system_info = {
    "software": {
        "Apache": "1.9.0",
        "MySQL": "1.4.0",
    },
    "configuration": {
        "debug_mode": True,
    },
    "files": [
        {
            "path": "/config/api_keys.txt",
            "content": "API_KEY=example_api_key_1234567890abcdefghijklmnopqrstuvwxyz"
        }
    ]
}

indicators = [
    {"ip_address": "192.168.100.50", "context": {"source": "firewall"}},
    {"ip_address": "192.168.100.100", "context": {"source": "ids", "threat_score": 85}},
]

print("Processing...")
result = coordinator.process_security_event(
    log_entries=log_entries,
    system_info=system_info,
    indicators=indicators
)

print("\n" + "="*60)
print("RESULT KEYS:")
print("="*60)
print(list(result.keys()))

print("\n" + "="*60)
print("ALERT COUNTS:")
print("="*60)
print(f"log_alerts: {len(result.get('log_alerts', []))}")
print(f"threat_alerts: {len(result.get('threat_alerts', []))}")
print(f"vulnerability_alerts: {len(result.get('vulnerability_alerts', []))}")
print(f"policy_alerts: {len(result.get('policy_alerts', []))}")

print("\n" + "="*60)
print("THREAT ALERTS (first 3):")
print("="*60)
for alert in result.get('threat_alerts', [])[:3]:
    print(f"  - {alert.get('severity')}: {alert.get('description')}")

print("\n" + "="*60)
print("VULNERABILITY ALERTS (first 3):")
print("="*60)
for alert in result.get('vulnerability_alerts', [])[:3]:
    print(f"  - {alert.get('severity')}: {alert.get('description')}")

print("\n" + "="*60)
print("FULL RESULT (JSON):")
print("="*60)
print(json.dumps(result, indent=2, default=str))
