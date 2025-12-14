# 🧪 Test Application Locally Before Deployment

## Why Test Locally?

- ✅ Catch errors before deploying
- ✅ Faster iteration (no build wait)
- ✅ Verify all features work
- ✅ Check file structure
- ✅ Ensure imports work correctly

---

## Step 1: Install Dependencies

### Option A: Using pip (Recommended)

```bash
cd cybersecurity-multi-agent-system

# Install all required packages
pip install streamlit langgraph pandas plotly
```

### Option B: Using requirements file

```bash
cd cybersecurity-multi-agent-system

# Install from requirements file
pip install -r requirements_hf.txt
```

### Option C: Using virtual environment (Best Practice)

```bash
cd cybersecurity-multi-agent-system

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install streamlit langgraph pandas plotly
```

---

## Step 2: Verify File Structure

Make sure all files are in place:

```bash
# Check core files
ls -la app.py coordinator_langgraph.py config.json

# Check agents folder
ls -la agents/

# Should see:
# - app.py
# - coordinator_langgraph.py
# - config.json
# - agents/__init__.py
# - agents/base_agent.py
# - agents/log_monitor_agent.py
# - agents/threat_intelligence_agent.py
# - agents/vulnerability_scanner_agent.py
# - agents/incident_response_agent.py
# - agents/policy_checker_agent.py
```

---

## Step 3: Test Imports

Test if all imports work:

```bash
# Test Python imports
python -c "from coordinator_langgraph import LangGraphCoordinator; print('✅ Imports work!')"
```

If you see errors, fix them before deploying!

---

## Step 4: Run Streamlit App

### Start the App

```bash
# Make sure you're in the project directory
cd cybersecurity-multi-agent-system

# Run Streamlit
streamlit run app.py
```

### What You Should See

1. **Terminal output:**
   ```
   You can now view your Streamlit app in your browser.
   Local URL: http://localhost:8501
   Network URL: http://192.168.x.x:8501
   ```

2. **Browser opens automatically** (or go to http://localhost:8501)

3. **App loads** with the cybersecurity dashboard

---

## Step 5: Test All Features

### Test 1: Initialize System ✅

1. **In the sidebar**, click "🔄 Initialize System"
2. **Expected:** Green success message "✅ System initialized!"
3. **Check sidebar:** Agent status should show all agents as "monitoring"

### Test 2: Dashboard Tab ✅

1. **Go to "📊 Dashboard" tab**
2. **Expected:**
   - Metrics show (Total Alerts, Critical Alerts, etc.)
   - Charts display (if there are alerts)
   - Agent capabilities expandable sections work

### Test 3: Analysis Tab - Demo Data ✅

1. **Go to "🔍 Analysis" tab**
2. **Keep "Use Demo Data" checked**
3. **Click "🚀 Run Security Analysis"**
4. **Expected:**
   - Spinner shows "Processing through multi-agent system..."
   - Success message appears
   - Results tab becomes available

### Test 4: Results Tab ✅

1. **Go to "📈 Results" tab**
2. **Expected:**
   - Metrics show alert counts
   - Charts display (pie chart, bar chart)
   - Detailed alerts in tabs (Log Alerts, Threat Alerts, etc.)
   - Incidents section shows created incidents
   - Export buttons work (JSON, CSV)

### Test 5: Manual Input ✅

1. **Go to "🔍 Analysis" tab**
2. **Uncheck "Use Demo Data"**
3. **Try different input methods:**
   - **Text Input:** Type some log entries
   - **File Upload:** Upload a log file
   - **Form Input:** Fill in system info
4. **Click "Run Security Analysis"**
5. **Expected:** Analysis completes with your data

### Test 6: About Tab ✅

1. **Go to "ℹ️ About" tab**
2. **Expected:** Documentation displays correctly

---

## Step 6: Check for Errors

### Common Issues to Check

1. **Import Errors:**
   - Check terminal for import errors
   - Fix missing dependencies

2. **File Not Found:**
   - Verify all files are in correct locations
   - Check file names are exact

3. **Runtime Errors:**
   - Check terminal for Python errors
   - Look for stack traces

4. **UI Issues:**
   - Check browser console (F12)
   - Look for JavaScript errors

---

## Step 7: Verify File Names

Before deploying, ensure file names match Hugging Face requirements:

```bash
# Check file names
ls -la | grep -E "(app.py|requirements|README)"

# Should see:
# app.py ✅
# requirements_hf.txt (will rename to requirements.txt)
# README_HF.md (will rename to README.md)
```

---

## Step 8: Test Requirements File

Verify requirements file is correct:

```bash
# Check requirements file
cat requirements_hf.txt

# Should contain:
# streamlit>=1.28.0
# langgraph>=0.0.40
# pandas>=2.0.0
# plotly>=5.17.0
```

---

## Quick Test Script

Create a test script to verify everything:

```bash
# Create test script
cat > test_local.py << 'EOF'
#!/usr/bin/env python3
"""Quick test script for local verification"""

print("Testing imports...")
try:
    from coordinator_langgraph import LangGraphCoordinator
    print("✅ Coordinator imports OK")
except ImportError as e:
    print(f"❌ Coordinator import failed: {e}")
    exit(1)

try:
    import streamlit
    print("✅ Streamlit imports OK")
except ImportError as e:
    print(f"❌ Streamlit import failed: {e}")
    exit(1)

try:
    import pandas
    print("✅ Pandas imports OK")
except ImportError as e:
    print(f"❌ Pandas import failed: {e}")
    exit(1)

try:
    import plotly
    print("✅ Plotly imports OK")
except ImportError as e:
    print(f"❌ Plotly import failed: {e}")
    exit(1)

print("\n✅ All imports successful!")
print("✅ Ready to run: streamlit run app.py")
EOF

# Run test
python test_local.py
```

---

## Troubleshooting Local Testing

### Problem: "ModuleNotFoundError: No module named 'streamlit'"

**Solution:**
```bash
pip install streamlit langgraph pandas plotly
```

### Problem: "ImportError: cannot import name 'LangGraphCoordinator'"

**Solution:**
- Check `coordinator_langgraph.py` exists
- Check file is in same directory as `app.py`
- Verify no syntax errors in coordinator file

### Problem: "FileNotFoundError: config.json"

**Solution:**
- Verify `config.json` exists
- Check you're running from correct directory

### Problem: Streamlit doesn't start

**Solution:**
```bash
# Check Streamlit is installed
streamlit --version

# Try explicit Python
python -m streamlit run app.py
```

### Problem: Port already in use

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502
```

---

## Pre-Deployment Checklist

Before uploading to Hugging Face:

- [ ] ✅ App runs locally without errors
- [ ] ✅ All imports work
- [ ] ✅ Initialize System works
- [ ] ✅ Dashboard displays correctly
- [ ] ✅ Analysis with demo data works
- [ ] ✅ Results tab shows data
- [ ] ✅ Manual input works
- [ ] ✅ Export functions work
- [ ] ✅ All file names are correct
- [ ] ✅ Requirements file is correct
- [ ] ✅ No console errors
- [ ] ✅ No terminal errors

---

## Quick Test Commands

```bash
# 1. Install dependencies
pip install streamlit langgraph pandas plotly

# 2. Test imports
python -c "from coordinator_langgraph import LangGraphCoordinator; print('OK')"

# 3. Run app
streamlit run app.py

# 4. Test in browser
# - Go to http://localhost:8501
# - Test all features
# - Check for errors
```

---

## What to Test Before Deploying

### Must Test:
1. ✅ App starts without errors
2. ✅ Initialize System works
3. ✅ Demo analysis completes
4. ✅ Results display correctly
5. ✅ All tabs work

### Should Test:
1. ✅ Manual input works
2. ✅ File upload works
3. ✅ Export functions work
4. ✅ Charts render correctly
5. ✅ No console errors

### Nice to Test:
1. ✅ Different input combinations
2. ✅ Edge cases (empty inputs, etc.)
3. ✅ Performance (response time)

---

## After Local Testing

Once everything works locally:

1. ✅ **Verify file structure** matches Hugging Face requirements
2. ✅ **Check file names** are correct
3. ✅ **Test requirements file** installs correctly
4. ✅ **Document any issues** you found
5. ✅ **Ready to deploy!** Follow `HOW_TO_UPLOAD_FILES.md`

---

## Summary

**Quick Local Test:**
```bash
# 1. Install
pip install streamlit langgraph pandas plotly

# 2. Run
streamlit run app.py

# 3. Test
# - Initialize system
# - Run demo analysis
# - Check results
# - Verify no errors
```

**If everything works locally, it will work on Hugging Face! 🚀**

