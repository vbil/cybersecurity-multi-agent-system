"""
Example: Using External APIs WITHOUT RAG
Demonstrates how to connect to external sources using direct HTTP API calls
"""

from agents.external_api_agent import ExternalAPIAgent
import os

def example_nvd_api():
    """Example: Using NVD API (FREE, no API key needed)"""
    print("=" * 60)
    print("Example 1: NVD API (Free, No Key Required)")
    print("=" * 60)
    
    # Create agent - no config needed for NVD
    agent = ExternalAPIAgent()
    
    # Search for CVEs related to Apache
    print("\n🔍 Searching for Apache-related CVEs...")
    cves = agent.search_cves_by_keyword("Apache", limit=3)
    
    for cve in cves:
        print(f"\n  CVE ID: {cve['id']}")
        print(f"  Description: {cve['description'][:100]}...")
        print(f"  Severity: {cve['severity']}")
        print(f"  CVSS Score: {cve['cvss_score']}")
    
    # Fetch specific CVE
    print("\n\n🔍 Fetching specific CVE...")
    cve = agent.fetch_cve_from_nvd("CVE-2024-0001")
    if cve:
        print(f"  Found: {cve['id']}")
        print(f"  Description: {cve['description']}")
    else:
        print("  (Note: CVE-2024-0001 is a demo ID, use real CVE IDs)")


def example_abuseipdb_api():
    """Example: Using AbuseIPDB API (requires API key)"""
    print("\n" + "=" * 60)
    print("Example 2: AbuseIPDB API (Requires API Key)")
    print("=" * 60)
    
    # Get API key from environment or config
    api_key = os.getenv("ABUSEIPDB_API_KEY")
    
    if not api_key:
        print("\n⚠️  API key not found!")
        print("   Set environment variable: export ABUSEIPDB_API_KEY='your_key'")
        print("   Get free key at: https://www.abuseipdb.com")
        return
    
    # Create agent with API key
    agent = ExternalAPIAgent({
        "abuseipdb_api_key": api_key
    })
    
    # Check IP reputation
    print("\n🔍 Checking IP reputation...")
    test_ip = "192.168.1.100"  # Replace with real IP
    ip_info = agent.check_ip_reputation(test_ip)
    
    if ip_info:
        print(f"\n  IP: {ip_info['ip']}")
        print(f"  Abuse Confidence: {ip_info['abuse_confidence']}%")
        print(f"  Country: {ip_info['country']}")
        print(f"  Reports: {ip_info['reports_count']}")
        print(f"  Whitelisted: {ip_info['is_whitelisted']}")
    else:
        print("  Failed to check IP (check API key or network)")


def example_virustotal_api():
    """Example: Using VirusTotal API (requires API key)"""
    print("\n" + "=" * 60)
    print("Example 3: VirusTotal API (Requires API Key)")
    print("=" * 60)
    
    # Get API key from environment
    api_key = os.getenv("VIRUSTOTAL_API_KEY")
    
    if not api_key:
        print("\n⚠️  API key not found!")
        print("   Set environment variable: export VIRUSTOTAL_API_KEY='your_key'")
        print("   Get free key at: https://www.virustotal.com")
        return
    
    # Create agent with API key
    agent = ExternalAPIAgent({
        "virustotal_api_key": api_key
    })
    
    # Check file hash
    print("\n🔍 Checking file hash...")
    test_hash = "44d88612fea8a8f36de82e1278abb02f"  # Example hash
    hash_info = agent.check_hash_virustotal(test_hash)
    
    if hash_info:
        print(f"\n  Hash: {hash_info['hash']}")
        print(f"  Detections: {hash_info['positives']}/{hash_info['total']}")
        print(f"  Scan Date: {hash_info['scan_date']}")
        if hash_info['positives'] > 0:
            print(f"  ⚠️  MALICIOUS DETECTED!")
    else:
        print("  Hash not found or API error")


def example_software_vulnerability_check():
    """Example: Check software vulnerabilities using external APIs"""
    print("\n" + "=" * 60)
    print("Example 4: Software Vulnerability Check (NVD API)")
    print("=" * 60)
    
    # Create agent
    agent = ExternalAPIAgent()
    
    # Check software
    software = {
        "Apache": "2.4.50",
        "Python": "3.9.0"
    }
    
    print("\n🔍 Checking software vulnerabilities...")
    for name, version in software.items():
        print(f"\n  Checking {name} {version}...")
        alerts = agent.check_software_vulnerability(name, version)
        
        if alerts:
            for alert in alerts:
                print(f"    ⚠️  {alert.severity.value}: {alert.description[:80]}...")
        else:
            print(f"    ✅ No vulnerabilities found (or API limit reached)")


def main():
    """Run all examples"""
    print("\n" + "=" * 60)
    print("External API Examples (NO RAG Required)")
    print("=" * 60)
    print("\nThese examples show how to connect to external sources")
    print("using direct HTTP API calls - NO RAG needed!\n")
    
    # Example 1: NVD (works without API key)
    example_nvd_api()
    
    # Example 2: AbuseIPDB (needs API key)
    example_abuseipdb_api()
    
    # Example 3: VirusTotal (needs API key)
    example_virustotal_api()
    
    # Example 4: Software vulnerability check
    example_software_vulnerability_check()
    
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    print("\n✅ External APIs work WITHOUT RAG")
    print("✅ Just use HTTP requests (requests library)")
    print("✅ NVD API is FREE and doesn't need a key")
    print("✅ Other APIs need keys but have free tiers")
    print("\n🚀 You can use both RAG and External APIs together!")


if __name__ == "__main__":
    main()
