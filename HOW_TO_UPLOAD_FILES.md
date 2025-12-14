# 📤 How to Upload Files to Hugging Face Spaces

## Detailed Step-by-Step Guide

### Step 1: Create Your Space

1. **Go to Hugging Face Spaces**
   - Visit: https://huggingface.co/spaces
   - Make sure you're logged in (create account if needed)

2. **Click "Create new Space"**
   - Button is usually in the top right corner
   - Or click: https://huggingface.co/new-space

3. **Fill in Space Details**
   ```
   Owner: your-username (auto-filled)
   Space name: cybersecurity-multi-agent-system
   SDK: Streamlit ⭐ (IMPORTANT: Select this!)
   Hardware: CPU basic (free)
   Visibility: Public (for free hosting)
   ```

4. **Click "Create Space"**
   - You'll be redirected to your new Space

---

### Step 2: Navigate to Files Tab

1. **In your Space, click "Files and versions" tab**
   - This is usually the default tab
   - You'll see an empty repository

2. **You'll see options:**
   - "Add file" button (top right)
   - Empty file list
   - Option to upload files or create files

---

### Step 3: Upload Files - Method 1 (Recommended: Upload Files)

#### Option A: Upload Individual Files

1. **Click "Add file" button** (top right)
2. **Select "Upload files"** from dropdown
3. **Click "Browse files"** or drag and drop
4. **Select files one by one:**

   **First, upload core files:**
   - Select `app.py` from your computer
   - Click "Upload"
   - Wait for upload to complete
   
   - Select `coordinator_langgraph.py`
   - Click "Upload"
   
   - Select `config.json`
   - Click "Upload"

5. **Upload requirements and README:**
   - Select `requirements_hf.txt`
   - After upload, click on the file name
   - Click "Edit" button
   - Rename to `requirements.txt`
   - Click "Commit changes"
   
   - Select `README_HF.md`
   - After upload, click on the file name
   - Click "Edit" button
   - Rename to `README.md`
   - Click "Commit changes"

#### Option B: Upload Multiple Files at Once

1. **Click "Add file" → "Upload files"**
2. **Hold Ctrl (Windows) or Cmd (Mac)** and select multiple files:
   - `app.py`
   - `coordinator_langgraph.py`
   - `config.json`
   - `requirements_hf.txt`
   - `README_HF.md`
3. **Click "Upload"**
4. **After upload, rename the files:**
   - Click on `requirements_hf.txt`
   - Click "Edit" → Rename to `requirements.txt` → "Commit"
   - Click on `README_HF.md`
   - Click "Edit" → Rename to `README.md` → "Commit"

---

### Step 4: Create Agents Folder

1. **Click "Add file" button**
2. **Select "Create new file"**
3. **In the file path, type:** `agents/__init__.py`
   - The `/` creates the folder automatically
4. **Copy content from your local `agents/__init__.py`**
5. **Paste into the editor**
6. **Click "Commit new file"** at bottom

---

### Step 5: Upload Agent Files

**Method 1: Upload to agents folder**

1. **Click on `agents/` folder** in the file list
2. **Click "Add file" → "Upload files"**
3. **Select all agent files:**
   - `agents/base_agent.py`
   - `agents/log_monitor_agent.py`
   - `agents/threat_intelligence_agent.py`
   - `agents/vulnerability_scanner_agent.py`
   - `agents/incident_response_agent.py`
   - `agents/policy_checker_agent.py`
4. **Click "Upload"**

**Method 2: Create files manually**

For each agent file:
1. **Click "Add file" → "Create new file"**
2. **Type path:** `agents/base_agent.py` (for example)
3. **Copy content from your local file**
4. **Paste into editor**
5. **Click "Commit new file"**

---

### Step 6: Verify All Files

After uploading, verify you have:

**Root level:**
- ✅ `app.py`
- ✅ `coordinator_langgraph.py`
- ✅ `config.json`
- ✅ `requirements.txt` (renamed from requirements_hf.txt)
- ✅ `README.md` (renamed from README_HF.md)

**agents/ folder:**
- ✅ `agents/__init__.py`
- ✅ `agents/base_agent.py`
- ✅ `agents/log_monitor_agent.py`
- ✅ `agents/threat_intelligence_agent.py`
- ✅ `agents/vulnerability_scanner_agent.py`
- ✅ `agents/incident_response_agent.py`
- ✅ `agents/policy_checker_agent.py`

---

### Step 7: Wait for Build

1. **Go to "Logs" tab** (next to "Files and versions")
2. **Watch the build process:**
   - You'll see: "Building..."
   - Installing dependencies
   - Starting app
   - "Your app is ready!"
3. **Build takes 2-5 minutes**

---

### Step 8: Access Your App

1. **Go to "App" tab** (or click your Space URL)
2. **Your app URL:**
   ```
   https://your-username-cybersecurity-multi-agent-system.hf.space
   ```
3. **Test the app:**
   - Click "Initialize System"
   - Run demo analysis
   - Check results!

---

## Alternative: Using Git (Advanced)

If you prefer Git:

### Step 1: Initialize Git (if not already)
```bash
cd cybersecurity-multi-agent-system
git init
git add .
git commit -m "Initial commit"
```

### Step 2: Add Hugging Face Remote
```bash
git remote add origin https://huggingface.co/spaces/your-username/cybersecurity-multi-agent-system
```

### Step 3: Push Files
```bash
git push origin main
```

**Note:** You'll need to rename files first:
```bash
cp requirements_hf.txt requirements.txt
cp README_HF.md README.md
git add requirements.txt README.md
git commit -m "Add requirements and README"
git push origin main
```

---

## File Upload Tips

### ✅ Best Practices

1. **Upload in order:**
   - Core files first
   - Then requirements/README
   - Then agents folder

2. **Rename immediately:**
   - Don't forget to rename `requirements_hf.txt` → `requirements.txt`
   - Don't forget to rename `README_HF.md` → `README.md`

3. **Verify file names:**
   - `app.py` (exact name, lowercase)
   - `requirements.txt` (exact name)
   - `README.md` (exact name, uppercase README)

4. **Check file sizes:**
   - All files should upload quickly
   - If upload fails, try individual files

### ⚠️ Common Mistakes

1. **Wrong file names:**
   - ❌ `app_streamlit.py` → ✅ `app.py`
   - ❌ `requirements_hf.txt` → ✅ `requirements.txt`
   - ❌ `readme.md` → ✅ `README.md`

2. **Missing agents folder:**
   - Make sure to create `agents/` folder
   - Upload files inside the folder

3. **Forgetting to rename:**
   - Always rename `requirements_hf.txt` → `requirements.txt`
   - Always rename `README_HF.md` → `README.md`

---

## Troubleshooting Upload Issues

### Problem: Upload button doesn't work
**Solution:**
- Try refreshing the page
- Check your internet connection
- Try a different browser

### Problem: File upload fails
**Solution:**
- Try uploading one file at a time
- Check file size (should be small)
- Verify file isn't corrupted

### Problem: Can't create agents folder
**Solution:**
- Create folder by typing `agents/filename.py` in "Create new file"
- The folder is created automatically

### Problem: Can't rename files
**Solution:**
- Click on the file name
- Click "Edit" button
- Change the filename in the path
- Click "Commit changes"

### Problem: Build fails after upload
**Solution:**
- Check "Logs" tab for errors
- Verify all files uploaded correctly
- Check file names are exact
- Ensure `requirements.txt` exists (not `requirements_hf.txt`)

---

## Quick Upload Checklist

Before you start:
- [ ] Have all files ready on your computer
- [ ] Know your Hugging Face username
- [ ] Have internet connection

During upload:
- [ ] Upload `app.py`
- [ ] Upload `coordinator_langgraph.py`
- [ ] Upload `config.json`
- [ ] Upload `requirements_hf.txt` → Rename to `requirements.txt`
- [ ] Upload `README_HF.md` → Rename to `README.md`
- [ ] Create `agents/` folder
- [ ] Upload all 7 agent files to `agents/` folder

After upload:
- [ ] Verify all files are present
- [ ] Check file names are correct
- [ ] Go to "Logs" tab
- [ ] Wait for build to complete
- [ ] Test your app!

---

## Visual Guide (What You'll See)

### After Creating Space:
```
Your Space
├── Files and versions (tab)
├── App (tab - will be available after build)
├── Settings (tab)
└── Logs (tab)
```

### After Uploading Files:
```
Files and versions
├── app.py
├── coordinator_langgraph.py
├── config.json
├── requirements.txt ✅
├── README.md ✅
└── agents/
    ├── __init__.py
    ├── base_agent.py
    ├── log_monitor_agent.py
    ├── threat_intelligence_agent.py
    ├── vulnerability_scanner_agent.py
    ├── incident_response_agent.py
    └── policy_checker_agent.py
```

---

## Need Help?

- **Hugging Face Docs:** https://huggingface.co/docs/hub/spaces
- **Streamlit Docs:** https://docs.streamlit.io
- **Check Logs:** Always check "Logs" tab for errors

---

**You're ready to upload! Follow these steps and your app will be live! 🚀**

