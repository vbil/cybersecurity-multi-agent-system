# Testing on macOS

## Quick Answer

### ✅ Demo Mode (Works on macOS)
**Yes!** The demo mode works perfectly on macOS because it uses **simulated data**, not real system logs.

```bash
python main_langgraph.py --demo
```

### ⚠️ Real System Testing (Limited macOS Support)
The current `test_real_system.py` has **limited macOS support**. It only checks Linux/Windows log paths.

## What Works on macOS

### 1. ✅ Demo Mode
- Uses fake test data
- Works on any OS
- No system access needed
- **Perfect for testing the system**

### 2. ✅ Streamlit App
- Works on macOS
- Uses demo data by default
- You can manually input logs
- **Ready to use**

### 3. ✅ Manual Input
- Text input for logs
- File upload for log files
- Form input for system info
- **All work on macOS**

## macOS-Specific Testing

### Option 1: Use Updated Script
I've created `test_real_system_macos.py` that:
- ✅ Detects macOS automatically
- ✅ Reads macOS unified logs using `log` command
- ✅ Checks macOS log file paths
- ✅ Gathers macOS system information

**To use:**
```bash
python test_real_system_macos.py
```

**Note:** May require admin permissions for some logs.

### Option 2: Manual Log Collection

**macOS Log Locations:**
1. **Unified Logging** (recommended):
   ```bash
   log show --predicate 'eventMessage contains "authentication"' --last 1h
   log show --predicate 'process == "loginwindow"' --last 1h
   ```

2. **Traditional Logs:**
   - `/var/log/system.log`
   - `/var/log/secure.log` (if exists)
   - `~/Library/Logs/` (user logs)

3. **Console.app**:
   - Open Console.app
   - Export logs
   - Upload to Streamlit app

### Option 3: Use Streamlit App
1. Open Streamlit app: `streamlit run app.py`
2. Go to "Analysis" tab
3. Use "File Upload" to upload macOS logs
4. Or use "Text Input" to paste log entries

## macOS Log Reading Challenges

### 1. Unified Logging System
macOS uses a unified logging system that requires:
- `log` command (built-in)
- May need admin permissions
- Different format than traditional logs

### 2. Permission Issues
- System logs require admin access
- User logs are accessible
- Some logs are encrypted/protected

### 3. Log Format
- macOS logs use structured format
- May need parsing
- Different from Linux/Windows

## Recommended Approach for macOS

### For Demo/Testing:
✅ **Use Demo Mode** - Works perfectly, no system access needed

### For Real macOS Testing:
1. **Use Streamlit App** with file upload
2. **Export logs manually** from Console.app
3. **Use `log` command** to export specific logs
4. **Upload to Streamlit** for analysis

### Example: Export macOS Logs
```bash
# Export authentication logs
log show --predicate 'eventMessage contains "authentication"' --last 24h > auth_logs.txt

# Export system logs
log show --last 24h --style syslog > system_logs.txt

# Then upload to Streamlit app
```

## Summary

| Feature | macOS Support | Notes |
|---------|---------------|-------|
| Demo Mode | ✅ Full | Uses fake data |
| Streamlit App | ✅ Full | Works perfectly |
| Manual Input | ✅ Full | Text/file upload |
| Real Log Reading | ⚠️ Limited | Use updated script |
| Unified Logging | ⚠️ Partial | Requires permissions |

## Best Practice for macOS

**For quick testing:**
- Use demo mode ✅

**For real macOS logs:**
- Export logs manually
- Upload to Streamlit app
- Or use `test_real_system_macos.py`

---

**Bottom Line:** The system works great on macOS for demos and manual testing. For automated real log reading, use the macOS-specific script or manual export.

