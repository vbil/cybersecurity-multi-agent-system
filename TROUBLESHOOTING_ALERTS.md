# 🔧 Troubleshooting: Threat & Vulnerability Alerts Not Showing

## Issue
Results tab shows 0 threat alerts and 0 vulnerability alerts even though alerts should be generated.

## Quick Fix

### Step 1: Verify Demo Data is Selected

Make sure **ALL THREE** sections have "Demo Data" selected:
1. ✅ **Log Entries**: Select "Demo Data"
2. ✅ **System Information**: Select "Demo Data"  
3. ✅ **Threat Indicators**: Select "Demo Data"

### Step 2: Check Debug Output

After clicking "Run Security Analysis", you should see:
- 🔍 Debug info showing counts
- 📊 Result info showing alert counts

If you see:
- `indicators_count: 0` → Threat alerts won't be generated
- `system_info_present: False` → Vulnerability alerts won't be generated

### Step 3: Verify Results

After analysis completes:
1. Go to **Results** tab
2. Check the metrics at the top:
   - Should show counts > 0 for Threat Alerts and Vulnerability Alerts
3. Check the detailed alert tabs:
   - **Threat Alerts** tab should show alerts
   - **Vulnerability Alerts** tab should show alerts

---

## Expected Results with Demo Data

### Threat Alerts (Should show ~4-8 alerts)
- Suspicious IP: 192.168.100.50
- Suspicious IP: 192.168.100.100  
- High threat score IP: 192.168.100.100 (score: 85)
- Blocked IP: 203.0.113.50
- Suspicious domain: malicious-domain.com

### Vulnerability Alerts (Should show ~5-7 alerts)
- Critical: Apache 1.9.0 vulnerable to CVE-2024-0001
- High: MySQL 1.4.0 vulnerable to CVE-2024-0002
- Medium: Debug mode enabled
- Critical: Exposed API key
- Critical: Exposed password

---

## Common Issues

### Issue 1: Demo Data Not Selected

**Symptom**: All counts are 0

**Fix**: 
- Make sure "Demo Data" is selected for all three input sections
- Don't use "Text Input" or "File Upload" unless you have data

### Issue 2: Variables Not Set

**Symptom**: Debug shows `indicators_count: 0` or `system_info_present: False`

**Fix**:
- The demo data is set in the `else` block when "Demo Data" is selected
- Make sure you're selecting "Demo Data" radio button, not leaving it on "Text Input"

### Issue 3: Workflow Not Executing

**Symptom**: No errors but no alerts

**Fix**:
- Check the debug output - it should show alert counts
- If counts are 0, the workflow might not be routing correctly
- Try refreshing the page and re-initializing

### Issue 4: Results Not Displaying

**Symptom**: Alerts generated but UI shows 0

**Fix**:
- Check `st.session_state.results` is set
- Verify the Results tab is reading from `result.get("threat_alerts", [])`
- Check browser console for errors

---

## Manual Test

Run this in Python to verify alerts are generated:

```python
from coordinator_langgraph import LangGraphCoordinator

coordinator = LangGraphCoordinator({})
coordinator.start_monitoring()

result = coordinator.process_security_event(
    log_entries=["Failed password for user admin from 192.168.1.100"],
    system_info={
        "software": {"Apache": "1.9.0", "MySQL": "1.4.0"},
        "configuration": {"debug_mode": True},
        "files": [{"path": "/test", "content": "API_KEY=test123"}]
    },
    indicators=[{"ip_address": "192.168.100.50", "context": {"source": "firewall"}}]
)

print(f"Threat alerts: {len(result.get('threat_alerts', []))}")
print(f"Vulnerability alerts: {len(result.get('vulnerability_alerts', []))}")
```

**Expected output:**
- Threat alerts: > 0
- Vulnerability alerts: > 0

---

## Debug Steps

1. **Check Input Data**
   - Look at debug output after clicking "Run Security Analysis"
   - Verify all three inputs have data

2. **Check Results**
   - Look at result debug output
   - Verify alert counts are > 0

3. **Check UI Display**
   - Go to Results tab
   - Check if metrics show counts
   - Check if alert tabs show alerts

4. **Check Browser Console**
   - Press F12
   - Look for JavaScript errors
   - Check Network tab for failed requests

---

## If Still Not Working

1. **Clear Session State**
   - Refresh the page (F5)
   - Re-initialize the system

2. **Check Logs**
   - Look at terminal/console output
   - Check for error messages

3. **Verify Files**
   - Make sure all agent files are present
   - Check coordinator_langgraph.py exists

4. **Test Locally**
   - Run `python test_agents.py`
   - Should show alerts being generated

---

## Summary

**Most Common Fix:**
✅ Make sure "Demo Data" is selected for **ALL THREE** input sections before clicking "Run Security Analysis"

**If that doesn't work:**
- Check debug output
- Verify variables are set
- Check browser console
- Test with Python script

The system IS generating alerts (verified with test script) - the issue is likely in how the data is being passed or displayed in the UI.
