# ⚡ Quick Local Test (2 Minutes)

## Fastest Way to Test

### Step 1: Install Dependencies (30 seconds)

```bash
cd cybersecurity-multi-agent-system
pip install streamlit langgraph pandas plotly
```

### Step 2: Run the App (10 seconds)

```bash
streamlit run app.py
```

### Step 3: Test in Browser (1 minute)

1. Browser opens automatically (or go to http://localhost:8501)
2. Click **"🔄 Initialize System"** in sidebar
3. Go to **"🔍 Analysis"** tab
4. Keep **"Use Demo Data"** checked
5. Click **"🚀 Run Security Analysis"**
6. Go to **"📈 Results"** tab
7. Verify you see alerts and incidents

### ✅ If Everything Works:

- ✅ App loads without errors
- ✅ Initialize System works
- ✅ Analysis completes
- ✅ Results display correctly

**You're ready to deploy! 🚀**

---

## Using Test Script (Even Faster)

```bash
# Run automated test
./test_local.sh

# If all checks pass, run:
streamlit run app.py
```

---

## Common Issues

### "ModuleNotFoundError"
```bash
pip install streamlit langgraph pandas plotly
```

### "ImportError"
- Check you're in the correct directory
- Verify all files exist

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

---

**That's it! If it works locally, it will work on Hugging Face! ✅**

