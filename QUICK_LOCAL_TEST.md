# 🚀 Quick Local Test Before Hugging Face Deployment

## Fastest Way to Test

### Option 1: Direct Streamlit (Fastest) ⚡

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
streamlit run app.py

# 3. Open browser to http://localhost:8501
# 4. Test all features
```

**That's it!** If it works here, it will work on Hugging Face.

---

## Option 2: Docker Test (Exact Hugging Face Environment) 🐳

Test using the exact same Docker setup as Hugging Face:

```bash
# 1. Build Docker image
docker build -t cybersecurity-app .

# 2. Run container (simulates Hugging Face)
docker run -p 7860:7860 cybersecurity-app

# 3. Open browser to http://localhost:7860
# 4. Test all features
```

**This is the most accurate test!**

---

## Quick Test Checklist

### ✅ Step 1: Install Dependencies

```bash
cd cybersecurity-multi-agent-system
pip install -r requirements.txt
```

**Expected:** All packages install successfully

### ✅ Step 2: Test Imports

```bash
python -c "from coordinator_langgraph import LangGraphCoordinator; print('✅ Imports OK')"
```

**Expected:** `✅ Imports OK`

### ✅ Step 3: Run App

```bash
streamlit run app.py
```

**Expected:** Browser opens at http://localhost:8501

### ✅ Step 4: Test Features

1. **Initialize System** → Click button → Should see "✅ System initialized!"
2. **Run Demo Analysis** → Click "Run Analysis" → Should complete successfully
3. **View Results** → Go to Results tab → Should show alerts and charts
4. **Check Dashboard** → Should display metrics

---

## What to Test

### Must Test (Critical)

- [ ] ✅ App starts without errors
- [ ] ✅ "Initialize System" works
- [ ] ✅ Demo analysis completes
- [ ] ✅ Results display correctly
- [ ] ✅ No errors in terminal

### Should Test

- [ ] ✅ All tabs work (Dashboard, Analysis, Results, About)
- [ ] ✅ Charts render
- [ ] ✅ Export buttons work
- [ ] ✅ Manual input works

---

## Common Issues & Fixes

### Issue: "ModuleNotFoundError"

**Fix:**
```bash
pip install -r requirements.txt
```

### Issue: "ImportError: cannot import name 'LangGraphCoordinator'"

**Fix:**
- Check `coordinator_langgraph.py` exists
- Check you're in the right directory
- Run: `python -c "import sys; print(sys.path)"`

### Issue: Port already in use

**Fix:**
```bash
streamlit run app.py --server.port 8502
```

---

## Docker Test (Most Accurate)

### Build and Run

```bash
# Build image
docker build -t cybersecurity-app .

# Run container
docker run -p 7860:7860 cybersecurity-app
```

### Test in Browser

1. Open http://localhost:7860
2. Test all features
3. If it works here, it will work on Hugging Face!

---

## Quick Test Script

Save this as `test_local.sh`:

```bash
#!/bin/bash
echo "🧪 Testing Cybersecurity Multi-Agent System..."

# Test imports
echo "Testing imports..."
python -c "from coordinator_langgraph import LangGraphCoordinator; print('✅ Imports OK')" || exit 1

# Check files
echo "Checking files..."
[ -f "app.py" ] || { echo "❌ app.py missing"; exit 1; }
[ -f "coordinator_langgraph.py" ] || { echo "❌ coordinator_langgraph.py missing"; exit 1; }
[ -f "requirements.txt" ] || { echo "❌ requirements.txt missing"; exit 1; }
[ -d "agents" ] || { echo "❌ agents/ directory missing"; exit 1; }

echo "✅ All checks passed!"
echo "🚀 Ready to run: streamlit run app.py"
```

Run: `chmod +x test_local.sh && ./test_local.sh`

---

## After Testing

If everything works locally:

1. ✅ **Ready to deploy!**
2. ✅ Follow `HOW_TO_UPLOAD_FILES.md`
3. ✅ Upload all files to Hugging Face
4. ✅ It will work the same way!

---

## Summary

**Fastest Test:**
```bash
pip install -r requirements.txt
streamlit run app.py
```

**Most Accurate Test:**
```bash
docker build -t cybersecurity-app .
docker run -p 7860:7860 cybersecurity-app
```

**If it works locally, it will work on Hugging Face! 🚀**
