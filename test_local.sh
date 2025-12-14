#!/bin/bash
# Quick local test script for Cybersecurity Multi-Agent System

echo "🧪 Testing Cybersecurity Multi-Agent System..."
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Test Python availability
echo "1. Checking Python..."
if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
    echo -e "${RED}❌ Python not found${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Python found${NC}"

# Test imports
echo ""
echo "2. Testing imports..."
if python3 -c "from coordinator_langgraph import LangGraphCoordinator; print('OK')" 2>/dev/null || python -c "from coordinator_langgraph import LangGraphCoordinator; print('OK')" 2>/dev/null; then
    echo -e "${GREEN}✅ Imports OK${NC}"
else
    echo -e "${RED}❌ Import failed - install dependencies: pip install -r requirements.txt${NC}"
    exit 1
fi

# Check required files
echo ""
echo "3. Checking required files..."
files=("app.py" "coordinator_langgraph.py" "requirements.txt" "config.json")
all_files_ok=true

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo -e "${GREEN}✅ $file${NC}"
    else
        echo -e "${RED}❌ $file missing${NC}"
        all_files_ok=false
    fi
done

# Check agents directory
echo ""
echo "4. Checking agents directory..."
if [ -d "agents" ]; then
    echo -e "${GREEN}✅ agents/ directory exists${NC}"
    agent_files=("agents/__init__.py" "agents/base_agent.py" "agents/log_monitor_agent.py" "agents/threat_intelligence_agent.py" "agents/vulnerability_scanner_agent.py" "agents/incident_response_agent.py" "agents/policy_checker_agent.py")
    for file in "${agent_files[@]}"; do
        if [ -f "$file" ]; then
            echo -e "${GREEN}  ✅ $file${NC}"
        else
            echo -e "${YELLOW}  ⚠️  $file missing${NC}"
        fi
    done
else
    echo -e "${RED}❌ agents/ directory missing${NC}"
    all_files_ok=false
fi

# Check dependencies
echo ""
echo "5. Checking dependencies..."
deps=("streamlit" "langgraph" "pandas" "plotly" "requests")
missing_deps=()

for dep in "${deps[@]}"; do
    if python3 -c "import $dep" 2>/dev/null || python -c "import $dep" 2>/dev/null; then
        echo -e "${GREEN}  ✅ $dep${NC}"
    else
        echo -e "${RED}  ❌ $dep missing${NC}"
        missing_deps+=("$dep")
    fi
done

# Summary
echo ""
echo "=========================================="
if [ "$all_files_ok" = true ] && [ ${#missing_deps[@]} -eq 0 ]; then
    echo -e "${GREEN}✅ All checks passed!${NC}"
    echo ""
    echo "🚀 Ready to test:"
    echo "   streamlit run app.py"
    echo ""
    echo "Or test with Docker (exact Hugging Face environment):"
    echo "   docker build -t cybersecurity-app ."
    echo "   docker run -p 7860:7860 cybersecurity-app"
    exit 0
else
    echo -e "${RED}❌ Some checks failed${NC}"
    echo ""
    if [ ${#missing_deps[@]} -gt 0 ]; then
        echo "Install missing dependencies:"
        echo "   pip install -r requirements.txt"
    fi
    exit 1
fi
