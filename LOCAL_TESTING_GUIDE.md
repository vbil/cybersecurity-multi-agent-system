# 🧪 Local Testing Guide - Before Hugging Face Deployment

## Quick Start

### Fastest Method (Direct Streamlit)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run test script
python test_local.py

# 3. If tests pass, run the app
streamlit run app.py
```

**Open browser to http://localhost:8501 and test all features!**

---

## Three Ways to Test

### Method 1: Quick Test Script ⚡ (Recommended)

```bash
# Run automated test
python test_local.py
```

**Tests:**
- ✅ Python version
- ✅ All imports
- ✅ Required files
- ✅ Agents directory
- ✅ Coordinator initialization
- ✅ Basic functionality

**If all pass → Ready to deploy!**

---

### Method 2: Direct Streamlit Test 🚀

```bash
# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
```

**Then test in browser:**
1. Click "Initialize System"
2. Run demo analysis
3. Check results
4. Verify no errors

---

### Method 3: Docker Test 🐳 (Most Accurate)

**Simulates exact Hugging Face environment:**

```bash
# Build Docker image
docker build -t cybersecurity-app .

# Run container
docker run -p 7860:7860 cybersecurity-app
```

**Open http://localhost:7860**

**If it works here, it will work on Hugging Face!**

---

## Test Scripts Available

### 1. Python Test Script

```bash
python test_local.py
```

**What it tests:**
- Python version
- All imports
- File structure
- Coordinator initialization
- Basic functionality

### 2. Bash Test Script

```bash
./test_local.sh
```

**What it tests:**
- Python availability
- Imports
- Required files
- Agents directory
- Dependencies

### 3. Docker Test Script

```bash
./test_local_docker.sh
```

**What it does:**
- Builds Docker image
- Runs container
- Simulates Hugging Face environment

---

## Step-by-Step Testing

### Step 1: Run Automated Tests

```bash
python test_local.py
```

**Expected output:**
```
✅ Python version OK
✅ All imports OK
✅ All files present
✅ Coordinator initialized
✅ Basic functionality works
```

### Step 2: Test Streamlit App

```bash
streamlit run app.py
```

**Test in browser:**

1. **Initialize System**
   - Click "🔄 Initialize System"
   - Should see "✅ System initialized!"

2. **Dashboard**
   - Should show metrics
   - Should display agent status

3. **Analysis Tab**
   - Keep "Use Demo Data" checked
   - Click "🚀 Run Security Analysis"
   - Should complete successfully

4. **Results Tab**
   - Should show alerts
   - Should display charts
   - Should show incidents

### Step 3: Test Docker (Optional but Recommended)

```bash
docker build -t cybersecurity-app .
docker run -p 7860:7860 cybersecurity-app
```

**Test at http://localhost:7860**

**This is the most accurate test!**

---

## What to Test

### Critical Tests (Must Pass)

- [ ] ✅ App starts without errors
- [ ] ✅ "Initialize System" works
- [ ] ✅ Demo analysis completes
- [ ] ✅ Results display correctly
- [ ] ✅ No terminal errors
- [ ] ✅ No browser console errors

### Important Tests

- [ ] ✅ All tabs work
- [ ] ✅ Charts render
- [ ] ✅ Export buttons work
- [ ] ✅ Manual input works
- [ ] ✅ File upload works

---

## Common Issues & Solutions

### Issue: "ModuleNotFoundError"

**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "ImportError: cannot import name 'LangGraphCoordinator'"

**Solution:**
- Check `coordinator_langgraph.py` exists
- Check you're in the right directory
- Run: `python test_local.py`

### Issue: Port already in use

**Solution:**
```bash
streamlit run app.py --server.port 8502
```

### Issue: Docker build fails

**Solution:**
- Check `Dockerfile` exists
- Check `requirements.txt` exists
- Check all files are in place

---

## Pre-Deployment Checklist

Before uploading to Hugging Face:

- [ ] ✅ `python test_local.py` passes all tests
- [ ] ✅ `streamlit run app.py` works
- [ ] ✅ All features tested in browser
- [ ] ✅ No errors in terminal
- [ ] ✅ No errors in browser console
- [ ] ✅ Docker test passes (optional but recommended)

---

## Quick Commands Reference

```bash
# Test everything
python test_local.py

# Test with bash script
./test_local.sh

# Run Streamlit
streamlit run app.py

# Test with Docker
docker build -t cybersecurity-app .
docker run -p 7860:7860 cybersecurity-app

# Install dependencies
pip install -r requirements.txt
```

---

## After Local Testing

If everything works locally:

1. ✅ **You're ready to deploy!**
2. ✅ Follow `HOW_TO_UPLOAD_FILES.md`
3. ✅ Upload all files to Hugging Face
4. ✅ It will work the same way!

---

## Summary

**Fastest Test:**
```bash
python test_local.py
streamlit run app.py
```

**Most Accurate Test:**
```bash
docker build -t cybersecurity-app .
docker run -p 7860:7860 cybersecurity-app
```

**If it works locally, it will work on Hugging Face! 🚀**
