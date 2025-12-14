#!/usr/bin/env python3
"""
Verify all files are ready for Hugging Face deployment
"""

import os
from pathlib import Path

def check_file_exists(filepath, required=True):
    """Check if a file exists"""
    exists = os.path.exists(filepath)
    status = "✅" if exists else ("❌" if required else "⚠️")
    print(f"{status} {filepath}")
    return exists

def main():
    print("="*60)
    print("🔍 Verifying Files for Hugging Face Deployment")
    print("="*60)
    print()
    
    required_files = [
        ("app.py", True),
        ("coordinator_langgraph.py", True),
        ("config.json", True),
        ("requirements_hf.txt", True),
        ("README_HF.md", True),
    ]
    
    required_agents = [
        ("agents/__init__.py", True),
        ("agents/base_agent.py", True),
        ("agents/log_monitor_agent.py", True),
        ("agents/threat_intelligence_agent.py", True),
        ("agents/vulnerability_scanner_agent.py", True),
        ("agents/incident_response_agent.py", True),
        ("agents/policy_checker_agent.py", True),
    ]
    
    print("📋 Core Files:")
    all_good = True
    for filepath, required in required_files:
        if not check_file_exists(filepath, required):
            if required:
                all_good = False
    
    print()
    print("🤖 Agent Files:")
    for filepath, required in required_agents:
        if not check_file_exists(filepath, required):
            if required:
                all_good = False
    
    print()
    print("="*60)
    if all_good:
        print("✅ All required files are present!")
        print()
        print("📝 Next Steps:")
        print("1. Go to https://huggingface.co/spaces")
        print("2. Create new Space (Streamlit SDK)")
        print("3. Upload all files listed above")
        print("4. Rename requirements_hf.txt → requirements.txt")
        print("5. Rename README_HF.md → README.md")
        print("6. Wait for build (2-5 minutes)")
        print()
        print("📖 See DEPLOY_NOW.md for detailed instructions")
    else:
        print("❌ Some required files are missing!")
        print("   Please ensure all files are present before deploying.")
    print("="*60)

if __name__ == "__main__":
    main()

