# 🚀 Deploy to Hugging Face - Step by Step

## Quick Deployment (5 minutes)

### Step 1: Create Hugging Face Account (if needed)
1. Go to: https://huggingface.co/join
2. Sign up (free, no credit card needed)

### Step 2: Create New Space
1. Go to: https://huggingface.co/spaces
2. Click **"Create new Space"** button (top right)
3. Fill in:
   - **Space name**: `cybersecurity-multi-agent-system` (or your choice)
   - **SDK**: Select **"Streamlit"** ⭐
   - **Visibility**: **"Public"** (for free hosting)
4. Click **"Create Space"**

### Step 3: Upload Files
In your new Space, go to **"Files and versions"** tab:

#### Upload these files one by one:

**Core Files:**
1. ✅ `app.py` → Upload as `app.py`
2. ✅ `coordinator_langgraph.py` → Upload as `coordinator_langgraph.py`
3. ✅ `config.json` → Upload as `config.json`

**Requirements & README:**
4. ✅ `requirements_hf.txt` → Upload and **rename to** `requirements.txt`
5. ✅ `README_HF.md` → Upload and **rename to** `README.md`

**Agents Directory:**
6. ✅ Create folder `agents/` in the Space
7. ✅ Upload all files from `agents/` folder:
   - `agents/__init__.py`
   - `agents/base_agent.py`
   - `agents/log_monitor_agent.py`
   - `agents/threat_intelligence_agent.py`
   - `agents/vulnerability_scanner_agent.py`
   - `agents/incident_response_agent.py`
   - `agents/policy_checker_agent.py`

### Step 4: Verify File Names
**CRITICAL:** These must be exact:
- ✅ `app.py` (not `app_streamlit.py`)
- ✅ `requirements.txt` (not `requirements_hf.txt`)
- ✅ `README.md` (not `README_HF.md`)

### Step 5: Wait for Build
1. Go to **"Logs"** tab
2. Watch the build process
3. Takes 2-5 minutes
4. You'll see: "Your app is ready!"

### Step 6: Access Your App
Your app will be live at:
```
https://your-username-cybersecurity-multi-agent-system.hf.space
```

## File Upload Checklist

Before deploying, verify you have:

- [ ] `app.py`
- [ ] `coordinator_langgraph.py`
- [ ] `config.json`
- [ ] `requirements.txt` (renamed from `requirements_hf.txt`)
- [ ] `README.md` (renamed from `README_HF.md`)
- [ ] `agents/__init__.py`
- [ ] `agents/base_agent.py`
- [ ] `agents/log_monitor_agent.py`
- [ ] `agents/threat_intelligence_agent.py`
- [ ] `agents/vulnerability_scanner_agent.py`
- [ ] `agents/incident_response_agent.py`
- [ ] `agents/policy_checker_agent.py`

## Testing After Deployment

1. **Open your app URL**
2. **Click "Initialize System"** in sidebar
3. **Go to "Analysis" tab**
4. **Keep "Use Demo Data" checked**
5. **Click "Run Security Analysis"**
6. **Check "Results" tab** for alerts and incidents

## Troubleshooting

### Build Fails?
- Check "Logs" tab for errors
- Verify all files uploaded
- Ensure `requirements.txt` has correct name

### App Doesn't Load?
- Check runtime logs
- Verify `app.py` is the main file
- Check for import errors

### Missing Dependencies?
- Verify `requirements.txt` includes:
  - streamlit
  - langgraph
  - pandas
  - plotly

## Quick Test Commands

After deployment, test these features:
1. ✅ Initialize system
2. ✅ Run demo analysis
3. ✅ View dashboard
4. ✅ Check results
5. ✅ Export results

---

**Ready? Let's deploy! 🚀**

