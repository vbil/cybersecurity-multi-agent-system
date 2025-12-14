# 📤 How to Upload Files to Hugging Face Spaces

## Simple Step-by-Step Guide

### Step 1: Go to Your Space

1. **Open your Space** in Hugging Face
   - URL: `https://huggingface.co/spaces/your-username/your-space-name`
   - Or go to https://huggingface.co/spaces and click on your Space

2. **Click "Files and versions" tab**
   - This is usually the default tab
   - You'll see an empty file list or existing files

---

### Step 2: Upload Files - Method 1 (Easiest)

#### Upload Individual Files

1. **Click "Add file" button** (top right corner)
   - You'll see a dropdown menu

2. **Select "Upload files"** from the dropdown

3. **Click "Browse files"** or drag and drop files

4. **Select files from your computer:**
   - Navigate to: `/Users/Vee/workspace/cybersecurity-multi-agent-system/`
   - Select files one by one or multiple at once

5. **Click "Upload"** button
   - Files will upload
   - You'll see progress

6. **Repeat for each file** or upload multiple at once

---

### Step 3: Upload Multiple Files at Once

**Faster method:**

1. **Click "Add file" → "Upload files"**

2. **Hold Ctrl (Windows) or Cmd (Mac)** and click multiple files:
   - `app.py`
   - `coordinator_langgraph.py`
   - `config.json`
   - `Dockerfile`
   - `requirements_hf.txt`
   - `README_HF.md`

3. **Click "Upload"**
   - All files upload at once

4. **After upload, rename files:**
   - Click on `requirements_hf.txt`
   - Click "Edit" button
   - Change name to `requirements.txt`
   - Click "Commit changes"
   
   - Click on `README_HF.md`
   - Click "Edit" button
   - Change name to `README.md`
   - Click "Commit changes"

---

### Step 4: Create Agents Folder

**Option A: Create folder by creating a file**

1. **Click "Add file" → "Create new file"**

2. **In the file path box, type:** `agents/__init__.py`
   - The `/` automatically creates the `agents` folder!

3. **Open your local file:** `agents/__init__.py`
   - Copy all the content

4. **Paste into the Hugging Face editor**

5. **Click "Commit new file"** at the bottom

**Option B: Upload directly to folder path**

1. **Click "Add file" → "Upload files"**

2. **When selecting files, the path will be shown**
   - You can't set folder in upload, so use Option A first

---

### Step 5: Upload Agent Files to agents/ Folder

**After creating the agents folder:**

1. **Click on `agents/` folder** in the file list
   - This opens the folder

2. **Click "Add file" → "Upload files"**

3. **Select all agent files:**
   - `base_agent.py`
   - `log_monitor_agent.py`
   - `threat_intelligence_agent.py`
   - `vulnerability_scanner_agent.py`
   - `incident_response_agent.py`
   - `policy_checker_agent.py`

4. **Click "Upload"**

---

### Step 6: Create Dockerfile (If Using Docker)

1. **Click "Add file" → "Create new file"**

2. **Name:** `Dockerfile` (exact name, no extension)

3. **Copy content from your local Dockerfile:**
   ```dockerfile
   FROM python:3.11-slim
   
   WORKDIR /app
   
   RUN apt-get update && apt-get install -y \
       && rm -rf /var/lib/apt/lists/*
   
   COPY requirements.txt .
   
   RUN pip install --no-cache-dir -r requirements.txt
   
   COPY . .
   
   EXPOSE 7860
   
   CMD ["streamlit", "run", "app.py", "--server.port", "7860", "--server.address", "0.0.0.0", "--server.headless", "true", "--server.enableXsrfProtection", "false"]
   ```

4. **Paste and click "Commit new file"**

---

## Visual Guide: What You'll See

### After Clicking "Add file":
```
┌─────────────────────────┐
│  Add file               │
├─────────────────────────┤
│  📄 Upload files        │ ← Click this
│  ✏️  Create new file    │
│  📁 Upload folder       │
└─────────────────────────┘
```

### Upload Dialog:
```
┌─────────────────────────────┐
│  Upload files to Space      │
├─────────────────────────────┤
│  [Browse files] or          │
│  Drag and drop files here   │
│                             │
│  Selected files:            │
│  ☑ app.py                  │
│  ☑ coordinator_langgraph.py│
│                             │
│  [Upload] [Cancel]          │
└─────────────────────────────┘
```

---

## Complete Upload Checklist

### Root Level Files (Upload first):
- [ ] `Dockerfile` (create new file, paste content)
- [ ] `app.py`
- [ ] `coordinator_langgraph.py`
- [ ] `config.json`
- [ ] `requirements_hf.txt` → **Rename to** `requirements.txt`
- [ ] `README_HF.md` → **Rename to** `README.md`

### Agents Folder:
- [ ] Create `agents/` folder (by creating `agents/__init__.py`)
- [ ] Upload `agents/base_agent.py`
- [ ] Upload `agents/log_monitor_agent.py`
- [ ] Upload `agents/threat_intelligence_agent.py`
- [ ] Upload `agents/vulnerability_scanner_agent.py`
- [ ] Upload `agents/incident_response_agent.py`
- [ ] Upload `agents/policy_checker_agent.py`

---

## How to Rename Files

1. **Click on the file name** (e.g., `requirements_hf.txt`)

2. **Click "Edit" button** (top right)

3. **In the file path, change the name:**
   - Change: `requirements_hf.txt`
   - To: `requirements.txt`

4. **Click "Commit changes"** at bottom

5. **File is renamed!**

---

## Tips for Faster Upload

### Tip 1: Upload in Batches
- Upload core files first (app.py, coordinator, config)
- Then upload requirements and README
- Then create agents folder
- Then upload agent files

### Tip 2: Use Drag and Drop
- Drag files directly from your computer
- Drop into the upload area
- Faster than clicking "Browse"

### Tip 3: Upload Multiple at Once
- Select multiple files (Ctrl/Cmd + click)
- Upload all at once
- Saves time

---

## Troubleshooting

### Problem: "Upload failed"
**Solution:**
- Check file size (should be small)
- Try uploading one file at a time
- Check internet connection
- Refresh page and try again

### Problem: "Can't create folder"
**Solution:**
- Create folder by typing `agents/filename.py` in "Create new file"
- The folder is created automatically

### Problem: "File already exists"
**Solution:**
- Delete the old file first
- Or click on file → "Edit" → Replace content

### Problem: "Can't rename file"
**Solution:**
- Click on file name
- Click "Edit" button
- Change name in file path
- Click "Commit changes"

---

## Quick Upload Order

**Recommended order:**

1. **Dockerfile** (create new file)
2. **Core files** (app.py, coordinator_langgraph.py, config.json)
3. **Config files** (requirements_hf.txt, README_HF.md) → then rename
4. **Create agents folder** (create agents/__init__.py)
5. **Upload agent files** (all 6 remaining files)

---

## After Uploading

1. **Verify all files are there:**
   - Check file list
   - Count files (should be 13 total)

2. **Check file names:**
   - `requirements.txt` (not `requirements_hf.txt`)
   - `README.md` (not `README_HF.md`)

3. **Go to "Logs" tab:**
   - Watch build process
   - Wait for "Your app is ready!"

4. **Test your app:**
   - Go to "App" tab
   - Initialize system
   - Run analysis

---

## Summary

**Simple process:**
1. Click "Add file" → "Upload files"
2. Select files from your computer
3. Click "Upload"
4. Rename `requirements_hf.txt` → `requirements.txt`
5. Rename `README_HF.md` → `README.md`
6. Create `agents/` folder
7. Upload agent files
8. Done!

---

**That's it! Follow these steps and your files will be uploaded! 🚀**

