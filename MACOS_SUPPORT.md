# macOS Support for Cybersecurity System

## Current Status

### ✅ Demo Mode (Works on macOS)
The **demo mode uses simulated data**, so it works perfectly on macOS, Windows, and Linux. It doesn't actually read your system logs.

### ⚠️ Real System Testing (Needs macOS Support)
The `test_real_system.py` script currently only checks:
- Linux log paths (`/var/log/auth.log`, etc.)
- Windows log paths
- **Missing macOS log paths**

## What Works on macOS

### 1. Demo Mode ✅
```bash
python main_langgraph.py --demo
```
- Uses fake test data
- Works on any OS
- No system access needed

### 2. Streamlit App ✅
```bash
streamlit run app.py
```
- Works on macOS
- Uses demo data by default
- Platform-agnostic

### 3. Manual Input ✅
- You can manually input logs
- Upload log files
- Enter system info via forms
- All work on macOS

## What Needs macOS Support

### Real System Log Reading
To test against **actual macOS logs**, you need macOS-specific paths:

**macOS Log Locations:**
- `/var/log/system.log` - System logs
- `/var/log/secure.log` - Security logs (if exists)
- `~/Library/Logs/` - User application logs
- Console.app database - Unified logging system
- `/private/var/log/` - System logs (requires admin)

**macOS Unified Logging:**
macOS uses a unified logging system that requires the `log` command:
```bash
log show --predicate 'process == "loginwindow"' --last 1h
log show --predicate 'eventMessage contains "authentication"' --last 1h
```

## Updated Script for macOS

I'll create an updated version that supports macOS log reading.

