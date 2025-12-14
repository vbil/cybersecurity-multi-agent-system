#!/bin/bash
# Quick local test script for macOS/Linux

echo "=========================================="
echo "🧪 Testing Cybersecurity App Locally"
echo "=========================================="
echo ""

# Check if in correct directory
if [ ! -f "app.py" ]; then
    echo "❌ Error: app.py not found!"
    echo "   Please run this script from the project directory"
    exit 1
fi

echo "✅ Found app.py"
echo ""

# Check Python
echo "📋 Checking Python..."
python --version
if [ $? -ne 0 ]; then
    echo "❌ Python not found!"
    exit 1
fi
echo ""

# Check dependencies
echo "📦 Checking dependencies..."
python -c "import streamlit" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Streamlit not installed"
    echo "   Installing dependencies..."
    pip install streamlit langgraph pandas plotly
else
    echo "✅ Streamlit installed"
fi

python -c "import langgraph" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  LangGraph not installed"
    pip install langgraph
else
    echo "✅ LangGraph installed"
fi

python -c "import pandas" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Pandas not installed"
    pip install pandas
else
    echo "✅ Pandas installed"
fi

python -c "import plotly" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Plotly not installed"
    pip install plotly
else
    echo "✅ Plotly installed"
fi
echo ""

# Test imports
echo "🔍 Testing imports..."
python -c "from coordinator_langgraph import LangGraphCoordinator" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ Coordinator imports OK"
else
    echo "❌ Coordinator import failed!"
    echo "   Check coordinator_langgraph.py exists"
    exit 1
fi

python -c "from agents import LogMonitorAgent" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ Agents import OK"
else
    echo "❌ Agents import failed!"
    echo "   Check agents/ folder exists"
    exit 1
fi
echo ""

# Check file structure
echo "📁 Checking file structure..."
files=("app.py" "coordinator_langgraph.py" "config.json" "agents/__init__.py" "agents/base_agent.py")
for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ $file missing!"
        exit 1
    fi
done
echo ""

# All checks passed
echo "=========================================="
echo "✅ All checks passed!"
echo "=========================================="
echo ""
echo "🚀 Ready to run:"
echo "   streamlit run app.py"
echo ""
echo "Then open: http://localhost:8501"
echo ""

