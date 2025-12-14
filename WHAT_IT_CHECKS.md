# What the Cybersecurity Multi-Agent System Checks

This document provides a detailed explanation of what each agent monitors, detects, and checks in the cybersecurity system.

---

## 🔍 1. Log Monitor Agent

### What It Monitors:
- **System logs** (authentication, access, errors)
- **Application logs** (web server, database, application events)
- **Real-time log streams**

### What It Detects:

#### A. Attack Pattern Detection (Regex-based)
1. **Brute Force Attacks**
   - Patterns: `"Failed password"`, `"authentication failure"`, `"invalid login"`
   - Severity: MEDIUM
   - Example: `"Failed password for user admin from 192.168.1.100"`

2. **SQL Injection Attempts**
   - Patterns: `"union.*select"`, `"';.*--"`, `"or\s+1\s*=\s*1"`
   - Severity: HIGH
   - Example: `"SELECT * FROM users WHERE id=1 OR 1=1--"`

3. **XSS (Cross-Site Scripting) Attempts**
   - Patterns: `"<script"`, `"javascript:"`, `"onerror\s*="`
   - Severity: MEDIUM
   - Example: `"<script>alert('XSS')</script>"`

4. **Path Traversal Attempts**
   - Patterns: `"\.\./"`, `"\.\.\\"`, `"/etc/passwd"`
   - Severity: MEDIUM
   - Example: `"../etc/passwd access attempt"`

#### B. Rate Limiting Detection
1. **Failed Login Rate**
   - Threshold: **5 failed attempts within 5 minutes (300 seconds)**
   - Triggers: HIGH severity alert for brute force
   - Example: If 5+ "Failed password" entries occur within 5 minutes

2. **Access Denied Rate**
   - Threshold: **10 access denials within 1 minute (60 seconds)**
   - Triggers: Alert for excessive access denials

### How It Works:
- Maintains a rolling buffer of last 10,000 log entries
- Analyzes each log entry in real-time
- Tracks time windows for rate limiting
- Extracts IP addresses for threat correlation

---

## 🕵️ 2. Threat Intelligence Agent

### What It Checks:
- **IP addresses** against known threat databases
- **Domain names** against malicious domain lists
- **File hashes** (MD5, SHA256) against malware databases
- **Attack patterns** against MITRE ATT&CK framework

### What It Detects:

#### A. Known Threat Indicators
1. **Suspicious IP Addresses**
   - Checks against threat intelligence feeds
   - Flags IPs in known malicious ranges (e.g., `192.168.100.*`)
   - Severity: HIGH
   - Example: IP `192.168.100.50` matches known APT group

2. **Malicious Domains**
   - Checks against known phishing/malware domains
   - Severity: MEDIUM
   - Example: `"suspicious-domain.com"` in threat database

3. **Malware File Hashes**
   - Compares file hashes against known malware signatures
   - Severity: CRITICAL
   - Example: SHA256 hash matches ransomware family

#### B. Threat Pattern Correlation
- **APT Groups**: Advanced Persistent Threat indicators
- **Ransomware Families**: Known ransomware signatures
- **Phishing Campaigns**: Email and domain patterns

### Current Threat Database:
```python
THREAT_PATTERNS = {
    "apt_group_1": {
        "indicators": ["specific_hash_1", "domain_xyz.com"],
        "tactics": ["initial_access"],
        "severity": "high"
    },
    "ransomware_group_a": {
        "indicators": ["file_extension_xyz"],
        "tactics": ["encryption"],
        "severity": "critical"
    }
}
```

### How It Works:
- Maintains databases of suspicious IPs, domains, and hashes
- Correlates indicators from multiple sources
- Shares threat intelligence with other agents
- Updates threat lists from external feeds (configurable)

---

## 🔎 3. Vulnerability Scanner Agent

### What It Scans:

#### A. Software Versions & CVEs
- Checks installed software versions against **CVE database**
- Identifies known vulnerabilities in:
  - Web servers (Apache, Nginx, IIS)
  - Databases (MySQL, PostgreSQL, MongoDB)
  - Frameworks (Django, Flask, Spring)
  - Operating systems
- Severity: Based on CVE severity (CRITICAL, HIGH, MEDIUM)

**Example Check:**
- Software: `Apache 2.0.0`
- CVE: `CVE-2024-0001` (Remote code execution)
- Result: CRITICAL alert if version matches affected range

#### B. Configuration Security
1. **Debug Mode Enabled**
   - Checks if debug mode is enabled in production
   - Severity: MEDIUM
   - Risk: Information disclosure, performance issues

2. **Weak Encryption**
   - Checks encryption algorithms (MD5, SHA1, DES)
   - Severity: HIGH
   - Risk: Weak cryptographic protection

3. **CORS Misconfiguration**
   - Checks if CORS allows all origins (`*`)
   - Severity: MEDIUM
   - Risk: Unauthorized cross-origin access

#### C. Exposed Secrets Detection
Scans files for exposed credentials using regex patterns:

1. **API Keys**
   - Pattern: `(api[_-]?key|apikey)\s*[=:]\s*['\"]?([a-zA-Z0-9]{20,})`
   - Severity: CRITICAL
   - Example: `API_KEY=sk_live_1234567890abcdef`

2. **Passwords**
   - Pattern: `(password|pwd)\s*[=:]\s*['\"]?([^\s'\"]+)`
   - Severity: CRITICAL
   - Example: `DB_PASSWORD=admin123`

3. **Secrets/Tokens**
   - Pattern: `(secret|token)\s*[=:]\s*['\"]?([a-zA-Z0-9]{16,})`
   - Severity: CRITICAL

**Files Scanned:**
- Configuration files (`.env`, `config.py`, `settings.json`)
- Source code files
- Deployment scripts

#### D. Network Configuration
- Checks for unnecessary open ports
- Flags vulnerable ports (21, 23, 135, 139, 445, 1433, 3306, 5432)
- Severity: MEDIUM

### Current CVE Database:
```python
KNOWN_CVES = {
    "CVE-2024-0001": {
        "severity": "critical",
        "description": "Remote code execution",
        "affected_versions": ["<2.0.0"]
    },
    "CVE-2024-0002": {
        "severity": "high",
        "description": "Privilege escalation",
        "affected_versions": ["<1.5.0"]
    }
}
```

---

## 📋 4. Policy Checker Agent

### What It Checks:

#### A. Password Policy Compliance
- **Minimum Length**: Checks if passwords meet minimum length (default: 12 characters)
  - Violation: Password length < 12
  - Severity: MEDIUM
  - Example: `password_length: 8` → Violation

- **Maximum Age**: Checks password age (default: 90 days)
  - Violation: Password age > 90 days
  - Severity: MEDIUM
  - Example: `password_age_days: 120` → Violation

#### B. Access Control Policy
- **Multi-Factor Authentication (MFA)**
  - Requirement: MFA must be enabled
  - Violation: `mfa_enabled: false` when required
  - Severity: HIGH
  - Risk: Single-factor authentication vulnerability

- **Session Timeout**
  - Requirement: Sessions must timeout (default: 30 minutes)
  - Violation: Session timeout > 30 minutes
  - Severity: MEDIUM
  - Example: `session_timeout: 60` → Violation

#### C. Encryption Policy
- **Encryption at Rest**
  - Requirement: Data must be encrypted at rest
  - Violation: `encryption_at_rest: false`
  - Severity: HIGH
  - Risk: Unencrypted data storage

- **Encryption in Transit**
  - Requirement: Data must be encrypted in transit (TLS/SSL)
  - Violation: `encryption_in_transit: false`
  - Severity: HIGH
  - Risk: Unencrypted network communication

### Current Policies:
```python
SECURITY_POLICIES = {
    "password_policy": {
        "min_length": 12,
        "max_age_days": 90
    },
    "access_control_policy": {
        "require_mfa": True,
        "session_timeout_minutes": 30
    },
    "encryption_policy": {
        "require_encryption_at_rest": True,
        "require_encryption_in_transit": True
    }
}
```

---

## 🚨 5. Incident Response Agent

### What It Does:

#### A. Incident Creation
- Automatically creates incidents from HIGH/CRITICAL alerts
- Assigns incident IDs: `INC-YYYYMMDDHHMMSS-N`
- Tracks incident status: DETECTED → INVESTIGATING → CONTAINED → RESOLVED

#### B. Alert Correlation
- Groups related alerts into single incidents
- Time window: 5 minutes for correlation
- Identifies attack campaigns from multiple alerts

#### C. Response Playbooks
Automated response actions based on incident type:

1. **Brute Force Detected**
   - Steps: Block source IP, Notify security team
   - Priority: HIGH

2. **Malware Detected**
   - Steps: Isolate affected system, Collect malware sample
   - Priority: CRITICAL

3. **SQL Injection**
   - Steps: Block malicious requests, Review application code
   - Priority: HIGH

4. **Data Exfiltration**
   - Steps: Block network connections, Identify data at risk
   - Priority: CRITICAL

### Response Playbooks:
```python
RESPONSE_PLAYBOOKS = {
    "brute_force_detected": {
        "steps": ["Block source IP", "Notify security team"],
        "priority": "high"
    },
    "malware_detected": {
        "steps": ["Isolate affected system", "Collect malware sample"],
        "priority": "critical"
    }
}
```

---

## 🔄 How Agents Work Together

### Workflow Example:

1. **Log Monitor** detects brute force → Generates HIGH alert
2. **Threat Intelligence** checks IP address → Correlates with known threats
3. **Incident Response** receives HIGH alert → Creates incident
4. **Vulnerability Scanner** scans system → Finds weak authentication
5. **Policy Checker** verifies password policy → Finds violations
6. **Incident Response** correlates all findings → Updates incident

### Alert Severity Levels:

- **CRITICAL**: Immediate action required (malware, data breach, exposed secrets)
- **HIGH**: Urgent attention (brute force, SQL injection, privilege escalation)
- **MEDIUM**: Important but not urgent (policy violations, suspicious activity)
- **LOW**: Informational (minor configuration issues)

---

## 📊 Summary of Checks

| Agent | What It Checks | Detection Methods |
|-------|---------------|-------------------|
| **Log Monitor** | Log patterns, rate limits | Regex, time windows |
| **Threat Intel** | IPs, domains, hashes | Database lookup, correlation |
| **Vulnerability Scanner** | Software versions, configs, secrets | CVE database, regex, file scanning |
| **Policy Checker** | Password, access, encryption policies | Policy comparison |
| **Incident Response** | Alert correlation, incident management | Playbooks, workflow |

---

## 🎯 Real-World Example

**Scenario**: Brute force attack detected

1. **Log Monitor** sees 5 failed logins in 5 minutes from `192.168.1.100`
   - Generates: `[HIGH] brute_force_detected`

2. **Threat Intelligence** checks IP `192.168.1.100`
   - Finds: IP in suspicious range `192.168.100.*`
   - Generates: `[HIGH] suspicious_ip`

3. **Incident Response** receives HIGH alerts
   - Creates: `INC-20251213095732-1`
   - Status: INVESTIGATING
   - Actions: Block IP, Notify team

4. **Vulnerability Scanner** scans system
   - Finds: Weak password policy (8 chars)
   - Generates: `[MEDIUM] password_policy_violation`

5. **Policy Checker** verifies policies
   - Finds: MFA not enabled
   - Generates: `[HIGH] access_control_policy_violation`

6. **Incident Response** correlates all findings
   - Updates incident with all related alerts
   - Escalates to security team

---

This comprehensive checking system provides **layered security defense** through multiple specialized agents working together!

