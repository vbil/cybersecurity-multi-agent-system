# What the System Tests Against

## Current Demo Mode (Default)

When you run `python main_langgraph.py --demo`, the system uses **simulated/hardcoded test data** - it does **NOT** scan your actual system. Here's what it's testing:

---

## 📝 Test Data Used in Demo

### 1. Simulated Log Entries
The system processes these **fake log entries**:

```python
log_entries = [
    "2024-01-15 10:23:45 Failed password for user admin from 192.168.1.100",
    "2024-01-15 10:23:46 Failed password for user admin from 192.168.1.100",
    "2024-01-15 10:23:47 Failed password for user admin from 192.168.1.100",
    "2024-01-15 10:24:00 SELECT * FROM users WHERE id=1 OR 1=1--",
]
```

**What it tests:**
- ✅ Brute force detection (3+ failed logins)
- ✅ SQL injection pattern detection
- ✅ Rate limiting (5 failures in 5 minutes)

**What it does NOT do:**
- ❌ Does NOT read your actual system logs
- ❌ Does NOT access `/var/log/` or Windows Event Logs
- ❌ Does NOT monitor real authentication attempts

---

### 2. Simulated System Information
The system scans this **fake system configuration**:

```python
system_info = {
    "software": {"web_server": "Apache 2.0.0"},
    "configuration": {"debug_mode": True},
    "password_policy": {"password_length": 8}
}
```

**What it tests:**
- ✅ Software version checking (Apache 2.0.0 against CVE database)
- ✅ Configuration security (debug mode enabled)
- ✅ Password policy compliance (8 chars < 12 minimum)

**What it does NOT do:**
- ❌ Does NOT scan your actual installed software
- ❌ Does NOT check your real system configuration
- ❌ Does NOT read your actual password policies
- ❌ Does NOT access your filesystem

---

### 3. Simulated Threat Indicators
The system checks these **fake indicators**:

```python
indicators = [
    {"ip_address": "192.168.100.50", "context": {"source": "firewall"}}
]
```

**What it tests:**
- ✅ IP address threat correlation
- ✅ Threat intelligence matching

**What it does NOT do:**
- ❌ Does NOT check your actual network traffic
- ❌ Does NOT query your firewall logs
- ❌ Does NOT monitor real IP addresses

---

## 🔍 What the Agents Actually Check

### Log Monitor Agent
**Checks:** The hardcoded log strings above
- Pattern matching against regex
- Rate limiting calculations
- **NOT your real logs**

### Threat Intelligence Agent
**Checks:** The hardcoded IP `192.168.100.50`
- Matches against internal threat database
- Checks if IP starts with `192.168.100`
- **NOT your real network traffic**

### Vulnerability Scanner Agent
**Checks:** The hardcoded system_info dictionary
- Compares `Apache 2.0.0` against CVE database
- Checks `debug_mode: True` flag
- **NOT your actual software**

### Policy Checker Agent
**Checks:** The hardcoded `password_policy` dictionary
- Compares `password_length: 8` against policy (min: 12)
- **NOT your actual system policies**

### Incident Response Agent
**Checks:** Alerts generated from above agents
- Creates incidents from HIGH/CRITICAL alerts
- **NOT real security incidents**

---

## ⚠️ Important: This is a DEMO System

**The system does NOT:**
- ❌ Access your filesystem
- ❌ Read your system logs
- ❌ Scan your installed software
- ❌ Check your network configuration
- ❌ Access your databases
- ❌ Read your configuration files
- ❌ Monitor real-time events
- ❌ Make any changes to your system

**It only:**
- ✅ Processes the hardcoded test data
- ✅ Demonstrates the workflow
- ✅ Shows how agents would work together
- ✅ Tests the detection logic

---

## 🚀 How to Test Against Your ACTUAL System

To test against your real system, you would need to:

### Option 1: Provide Real Log Files

```python
# Read your actual log files
with open('/var/log/auth.log', 'r') as f:
    real_logs = f.readlines()

coordinator.process_security_event(
    log_entries=real_logs,
    system_info=None,
    indicators=None
)
```

### Option 2: Provide Real System Info

```python
# Gather your actual system information
import subprocess
import json

# Get installed software
software = {
    "web_server": subprocess.check_output(['apache2', '-v']).decode(),
    "os": subprocess.check_output(['uname', '-a']).decode()
}

# Get configuration
config = {
    "debug_mode": False,  # Your actual setting
    "encryption_at_rest": True  # Your actual setting
}

coordinator.process_security_event(
    log_entries=[],
    system_info={"software": software, "configuration": config},
    indicators=None
)
```

### Option 3: Monitor Real Logs (Advanced)

You would need to:
1. Set up log file watchers
2. Parse your actual log formats
3. Extract real system information
4. Query real threat intelligence feeds

---

## 📊 Current Test Results Explained

When you run the demo, you see:

```
Alerts Generated:
  - Log alerts: 20
  - Threat alerts: 0
  - Vulnerability alerts: 0
  - Policy alerts: 0

Incidents Created: 2
```

**What this means:**
- **20 log alerts**: From the 4 hardcoded log entries (some duplicates from buffer)
- **0 threat alerts**: IP `192.168.100.50` might not match all patterns
- **0 vulnerability alerts**: System info might not trigger all checks
- **0 policy alerts**: Policy checker might not be triggered in this workflow
- **2 incidents**: Created from HIGH severity log alerts (SQL injection)

---

## 🎯 Summary

**Current State:**
- ✅ Tests against **simulated data**
- ✅ Demonstrates detection capabilities
- ✅ Shows workflow orchestration
- ❌ Does **NOT** test your actual system

**To Test Your Real System:**
- Modify `main_langgraph.py` to read real logs
- Provide actual system information
- Connect to real threat intelligence feeds
- Set up real-time log monitoring

**Safety:**
- ✅ Safe to run - doesn't access your system
- ✅ No changes made to your system
- ✅ Only processes test data
- ✅ Demonstrates capabilities only

---

## 💡 Example: Testing Real Logs

Create a file `test_real_system.py`:

```python
from coordinator_langgraph import LangGraphCoordinator

coordinator = LangGraphCoordinator()

# Read your actual log file
try:
    with open('/var/log/auth.log', 'r') as f:
        real_logs = [line.strip() for line in f.readlines()[-100:]]  # Last 100 lines
except FileNotFoundError:
    print("Log file not found. Using sample logs.")
    real_logs = []

# Get your actual system info
import platform
system_info = {
    "software": {
        "os": platform.system(),
        "os_version": platform.version()
    },
    "configuration": {
        "debug_mode": False  # Your actual setting
    }
}

# Process real data
result = coordinator.process_security_event(
    log_entries=real_logs,
    system_info=system_info,
    indicators=[]
)

print(f"Found {len(result['log_alerts'])} alerts from your logs!")
```

---

**Remember:** The current demo is safe and only processes test data. To test your actual system, you need to provide real data sources.

