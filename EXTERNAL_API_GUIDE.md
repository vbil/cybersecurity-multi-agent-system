# 🌐 External API Integration Guide (NO RAG Required)

## Quick Answer

**YES - You can connect to external sources WITHOUT RAG!**

**RAG vs Direct API Calls:**
- **RAG**: Semantic search in local/vector database
- **Direct API Calls**: Real-time data from external services (HTTP requests)

**Both work independently!**

---

## What You Can Connect To (Without RAG)

### ✅ Free APIs (No Authentication)

1. **NVD (National Vulnerability Database)**
   - CVE information
   - Vulnerability details
   - CVSS scores
   - **No API key needed!**

2. **Public Threat Feeds**
   - Abuse.ch Feodo Tracker
   - AlienVault OTX
   - Many others

### ✅ Paid/API Key Required

1. **VirusTotal**
   - File hash checking
   - URL scanning
   - IP reputation

2. **AbuseIPDB**
   - IP reputation
   - Abuse reports

3. **Shodan**
   - Device/port scanning
   - Service detection

4. **Censys**
   - Internet-wide scanning
   - Certificate transparency

---

## How It Works (No RAG)

### Direct HTTP API Calls

```python
import requests

# Example: Fetch CVE from NVD (FREE, no API key)
response = requests.get(
    "https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2024-0001"
)
cve_data = response.json()
```

**That's it!** No RAG, no vector database, just HTTP requests.

---

## Implementation Example

I've created `external_api_agent.py` that shows how to:

### 1. Connect to NVD API (Free)

```python
from agents.external_api_agent import ExternalAPIAgent

agent = ExternalAPIAgent()

# Fetch specific CVE
cve = agent.fetch_cve_from_nvd("CVE-2024-0001")

# Search CVEs by keyword
cves = agent.search_cves_by_keyword("Apache", limit=10)
```

### 2. Connect to AbuseIPDB (Requires API Key)

```python
# Set API key in environment variable
export ABUSEIPDB_API_KEY="your_key_here"

# Or in config
agent = ExternalAPIAgent({
    "abuseipdb_api_key": "your_key_here"
})

# Check IP reputation
ip_info = agent.check_ip_reputation("192.168.1.100")
```

### 3. Connect to VirusTotal (Requires API Key)

```python
# Set API key
export VIRUSTOTAL_API_KEY="your_key_here"

# Check file hash
hash_info = agent.check_hash_virustotal("abc123...")
```

---

## Integration with Existing Agents

### Option 1: Use as Standalone Agent

```python
from agents.external_api_agent import ExternalAPIAgent

external_agent = ExternalAPIAgent(config={
    "virustotal_api_key": os.getenv("VIRUSTOTAL_API_KEY"),
    "abuseipdb_api_key": os.getenv("ABUSEIPDB_API_KEY")
})

# Use in coordinator
alerts = external_agent.analyze({
    "ip_address": "192.168.1.100",
    "file_hash": "abc123..."
})
```

### Option 2: Integrate with Vulnerability Scanner

```python
# In vulnerability_scanner_agent.py
from .external_api_agent import ExternalAPIAgent

class VulnerabilityScannerAgent(BaseAgent):
    def __init__(self, config=None):
        super().__init__("vulnerability_scanner", ...)
        # Add external API agent
        self.external_api = ExternalAPIAgent(config)
    
    def _check_software_versions(self, software):
        alerts = []
        
        # Use external API (NO RAG)
        for name, version in software.items():
            external_alerts = self.external_api.check_software_vulnerability(name, version)
            alerts.extend(external_alerts)
        
        return alerts
```

### Option 3: Integrate with Threat Intelligence Agent

```python
# In threat_intelligence_agent.py
from .external_api_agent import ExternalAPIAgent

class ThreatIntelligenceAgent(BaseAgent):
    def __init__(self, config=None):
        super().__init__("threat_intel", ...)
        self.external_api = ExternalAPIAgent(config)
    
    def correlate_threat(self, indicators):
        alerts = []
        
        # Check IP on external APIs (NO RAG)
        if "ip_address" in indicators:
            ip_info = self.external_api.check_ip_reputation(indicators["ip_address"])
            if ip_info and ip_info["abuse_confidence"] > 50:
                # Create alert
                pass
        
        return alerts
```

---

## Available External APIs

### Free APIs (No Key Required)

| API | Purpose | Endpoint |
|-----|---------|----------|
| **NVD** | CVE database | `https://services.nvd.nist.gov/rest/json/cves/2.0` |
| **Abuse.ch** | Malware feeds | `https://feodotracker.abuse.ch/downloads/` |
| **AlienVault OTX** | Threat intelligence | `https://otx.alienvault.com/api/v1/` |

### Paid/Key Required APIs

| API | Purpose | Cost | Key Location |
|-----|---------|------|--------------|
| **VirusTotal** | File/URL scanning | Free tier available | [virustotal.com](https://www.virustotal.com) |
| **AbuseIPDB** | IP reputation | Free tier: 1,000/day | [abuseipdb.com](https://www.abuseipdb.com) |
| **Shodan** | Internet scanning | Paid | [shodan.io](https://www.shodan.io) |
| **Censys** | Certificate/device data | Paid | [censys.io](https://www.censys.io) |

---

## Configuration

### Environment Variables (Recommended)

```bash
# .env file or export
export VIRUSTOTAL_API_KEY="your_key"
export ABUSEIPDB_API_KEY="your_key"
export SHODAN_API_KEY="your_key"
```

### Config File

```json
{
  "agents": {
    "external_api": {
      "virustotal_api_key": "your_key",
      "abuseipdb_api_key": "your_key",
      "shodan_api_key": "your_key"
    }
  }
}
```

### In Code

```python
agent = ExternalAPIAgent({
    "virustotal_api_key": "your_key",
    "abuseipdb_api_key": "your_key"
})
```

---

## Example Usage

### Check Software Vulnerability (NVD - Free)

```python
from agents.external_api_agent import ExternalAPIAgent

agent = ExternalAPIAgent()

# Search for Apache vulnerabilities
cves = agent.search_cves_by_keyword("Apache 2.4", limit=5)

for cve in cves:
    print(f"{cve['id']}: {cve['description']}")
    print(f"Severity: {cve['severity']}, CVSS: {cve['cvss_score']}")
```

### Check IP Reputation (AbuseIPDB)

```python
agent = ExternalAPIAgent({
    "abuseipdb_api_key": "your_key"
})

ip_info = agent.check_ip_reputation("192.168.1.100")

if ip_info["abuse_confidence"] > 50:
    print(f"⚠️ Suspicious IP: {ip_info['abuse_confidence']}% abuse confidence")
    print(f"Reports: {ip_info['reports_count']}")
```

### Check File Hash (VirusTotal)

```python
agent = ExternalAPIAgent({
    "virustotal_api_key": "your_key"
})

hash_info = agent.check_hash_virustotal("abc123def456...")

if hash_info["positives"] > 0:
    print(f"🚨 Malicious: {hash_info['positives']}/{hash_info['total']} engines detected")
```

---

## RAG vs External APIs

| Feature | RAG | External APIs |
|---------|-----|---------------|
| **Purpose** | Semantic search in local DB | Real-time external data |
| **Data Source** | Local/vector database | External services |
| **Dependencies** | langchain, FAISS, embeddings | requests (standard library) |
| **Speed** | Fast (local) | Slower (network) |
| **Data Freshness** | Static (needs updates) | Real-time |
| **Cost** | Free (local) | Free/Paid (API limits) |
| **Use Case** | Search existing knowledge | Fetch new/current data |

**They complement each other!**

---

## Quick Start

### 1. Use NVD API (Free, No Key)

```python
from agents.external_api_agent import ExternalAPIAgent

agent = ExternalAPIAgent()

# Works immediately - no setup needed!
cves = agent.search_cves_by_keyword("Python", limit=5)
```

### 2. Add API Keys (Optional)

```bash
# Get free API keys
# VirusTotal: https://www.virustotal.com
# AbuseIPDB: https://www.abuseipdb.com

export VIRUSTOTAL_API_KEY="your_key"
export ABUSEIPDB_API_KEY="your_key"
```

### 3. Integrate with Coordinator

```python
# In coordinator_langgraph.py or coordinator.py
from agents.external_api_agent import ExternalAPIAgent

external_agent = ExternalAPIAgent(config)
alerts = external_agent.analyze(data)
```

---

## Summary

✅ **Yes, you can connect to external sources WITHOUT RAG**

**How:**
- Use direct HTTP API calls (requests library)
- No vector database needed
- No embeddings needed
- Just standard Python libraries

**Examples:**
- NVD API (free, no key)
- VirusTotal (free tier)
- AbuseIPDB (free tier)
- Many others

**Benefits:**
- Real-time data
- No RAG dependencies
- Simple HTTP requests
- Works immediately

**Use RAG for:** Semantic search in local knowledge base  
**Use External APIs for:** Real-time threat intelligence and CVE data

**They work together perfectly! 🚀**
