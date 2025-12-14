# 🚀 Quick Start: Deploy to Hugging Face Spaces

## 5-Minute Deployment

### Step 1: Create Hugging Face Account
1. Go to https://huggingface.co/join
2. Sign up (free)

### Step 2: Create New Space
1. Go to https://huggingface.co/spaces
2. Click **"Create new Space"**
3. Fill in:
   - **Name**: `cybersecurity-demo` (or your choice)
   - **SDK**: **Streamlit** ⭐
   - **Visibility**: **Public**
4. Click **"Create Space"**

### Step 3: Upload Files
1. In your Space, click **"Files and versions"** tab
2. Click **"Add file"** → **"Upload files"**
3. Upload these files:

**Required Files:**
- ✅ `app.py`
- ✅ `requirements_hf.txt` → **Rename to** `requirements.txt`
- ✅ `README_HF.md` → **Rename to** `README.md`
- ✅ `coordinator_langgraph.py`
- ✅ `config.json`

**Required Directory:**
- ✅ `agents/` folder with all files:
  - `__init__.py`
  - `base_agent.py`
  - `log_monitor_agent.py`
  - `threat_intelligence_agent.py`
  - `vulnerability_scanner_agent.py`
  - `incident_response_agent.py`
  - `policy_checker_agent.py`

### Step 4: Wait for Build
- Hugging Face automatically builds your app
- Takes 2-5 minutes
- Check **"Logs"** tab for progress

### Step 5: Access Your App
- Your app will be live at:
  ```
  https://your-username-cybersecurity-demo.hf.space
  ```

## File Checklist

Before uploading, make sure you have:

- [ ] `app.py` (Streamlit app)
- [ ] `requirements.txt` (dependencies - rename from requirements_hf.txt)
- [ ] `README.md` (description - rename from README_HF.md)
- [ ] `coordinator_langgraph.py`
- [ ] `config.json`
- [ ] `agents/__init__.py`
- [ ] `agents/base_agent.py`
- [ ] `agents/log_monitor_agent.py`
- [ ] `agents/threat_intelligence_agent.py`
- [ ] `agents/vulnerability_scanner_agent.py`
- [ ] `agents/incident_response_agent.py`
- [ ] `agents/policy_checker_agent.py`

## Important Notes

1. **File Names Matter:**
   - `app.py` - Must be exactly this name
   - `requirements.txt` - Must be exactly this name
   - `README.md` - Must be exactly this name

2. **First Build:**
   - First build takes longer (3-5 minutes)
   - Subsequent updates are faster

3. **Free Tier:**
   - ✅ Completely free
   - ✅ No credit card needed
   - ✅ Public Spaces only

## Troubleshooting

**Build fails?**
- Check "Logs" tab for errors
- Ensure all files are uploaded
- Verify `requirements.txt` is correct

**App doesn't load?**
- Check runtime logs
- Test locally first: `streamlit run app.py`

**Need help?**
- See `DEPLOYMENT_GUIDE.md` for detailed instructions
- Check Hugging Face docs: https://huggingface.co/docs/hub/spaces

---

**That's it! Your cybersecurity demo is now live! 🎉**

