# 🚀 Deploy to Hugging Face - Follow These Steps

## Step-by-Step Deployment

### Step 1: Create Your Space (2 minutes)

1. **Go to Hugging Face Spaces**
   - Open: https://huggingface.co/spaces
   - Make sure you're logged in (sign up if needed - it's free!)

2. **Click "Create new Space"** (top right button)

3. **Fill in the form:**
   ```
   Owner: your-username (auto-filled)
   Space name: cybersecurity-multi-agent-system
   SDK: Streamlit ⭐ (SELECT THIS!)
   Hardware: CPU basic (free)
   Visibility: Public (for free hosting)
   ```

4. **Click "Create Space"**
   - You'll be taken to your new Space

---

### Step 2: Upload Files (5 minutes)

#### A. Upload Core Files First

1. **Click "Files and versions" tab** (should be default)

2. **Click "Add file" button** (top right)

3. **Select "Upload files"**

4. **Upload these 3 files:**
   - `app.py`
   - `coordinator_langgraph.py`
   - `config.json`
   
   **How:** Click "Browse files" or drag and drop all 3 files at once

5. **Click "Upload"** button

#### B. Upload and Rename Config Files

1. **Click "Add file" → "Upload files"**

2. **Upload `requirements_hf.txt`**

3. **After upload, click on the file name `requirements_hf.txt`**

4. **Click "Edit" button** (top right of file view)

5. **In the file path, change:** `requirements_hf.txt` → `requirements.txt`

6. **Click "Commit changes"** at bottom

7. **Repeat for README:**
   - Upload `README_HF.md`
   - Click on file → "Edit"
   - Rename to `README.md`
   - Click "Commit changes"

#### C. Create Agents Folder

1. **Click "Add file" → "Create new file"**

2. **In the file path box, type:** `agents/__init__.py`
   - The `/` automatically creates the folder!

3. **Open your local `agents/__init__.py` file**
   - Copy all the content

4. **Paste into the Hugging Face editor**

5. **Click "Commit new file"** at bottom

#### D. Upload Agent Files

1. **Click on `agents/` folder** in the file list

2. **Click "Add file" → "Upload files"**

3. **Select all 6 remaining agent files:**
   - `base_agent.py`
   - `log_monitor_agent.py`
   - `threat_intelligence_agent.py`
   - `vulnerability_scanner_agent.py`
   - `incident_response_agent.py`
   - `policy_checker_agent.py`

4. **Click "Upload"**

---

### Step 3: Verify Files (1 minute)

Check you have these files:

**Root level (5 files):**
- ✅ `app.py`
- ✅ `coordinator_langgraph.py`
- ✅ `config.json`
- ✅ `requirements.txt` (renamed!)
- ✅ `README.md` (renamed!)

**agents/ folder (7 files):**
- ✅ `__init__.py`
- ✅ `base_agent.py`
- ✅ `log_monitor_agent.py`
- ✅ `threat_intelligence_agent.py`
- ✅ `vulnerability_scanner_agent.py`
- ✅ `incident_response_agent.py`
- ✅ `policy_checker_agent.py`

---

### Step 4: Wait for Build (2-5 minutes)

1. **Click "Logs" tab** (next to "Files and versions")

2. **Watch the build:**
   - Installing dependencies...
   - Building app...
   - Starting app...
   - "Your app is ready!" ✅

3. **Build takes 2-5 minutes** (first time is longer)

---

### Step 5: Test Your App! 🎉

1. **Click "App" tab** or go to your Space URL:
   ```
   https://your-username-cybersecurity-multi-agent-system.hf.space
   ```

2. **Test the app:**
   - Click "🔄 Initialize System" in sidebar
   - Go to "🔍 Analysis" tab
   - Keep "Use Demo Data" checked
   - Click "🚀 Run Security Analysis"
   - Check "📈 Results" tab

3. **If everything works, you're done! 🎉**

---

## Quick Reference

**Files to upload:** 12 files total
- 3 core files
- 2 config files (rename after upload)
- 7 agent files (in agents/ folder)

**Critical renames:**
- `requirements_hf.txt` → `requirements.txt`
- `README_HF.md` → `README.md`

**Build time:** 2-5 minutes

**Your app URL:**
```
https://your-username-cybersecurity-multi-agent-system.hf.space
```

---

## Troubleshooting

**Build fails?**
- Check "Logs" tab for errors
- Verify all files uploaded
- Check file names are exact

**App doesn't load?**
- Check runtime logs
- Verify `app.py` exists
- Check for import errors

**Need help?**
- See `HOW_TO_UPLOAD_FILES.md` for detailed guide
- Check Hugging Face docs: https://huggingface.co/docs/hub/spaces

---

**Ready? Let's deploy! Follow the steps above! 🚀**

