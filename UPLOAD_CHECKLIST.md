# ✅ Upload Checklist for Hugging Face

## Pre-Upload Checklist

Before starting:
- [ ] Have Hugging Face account (free)
- [ ] All files ready on your computer
- [ ] Know where files are located

## Files to Upload (12 files total)

### Core Files (3 files)
- [ ] `app.py`
- [ ] `coordinator_langgraph.py`
- [ ] `config.json`

### Configuration Files (2 files - RENAME AFTER UPLOAD)
- [ ] `requirements_hf.txt` → Rename to `requirements.txt`
- [ ] `README_HF.md` → Rename to `README.md`

### Agent Files (7 files in agents/ folder)
- [ ] `agents/__init__.py`
- [ ] `agents/base_agent.py`
- [ ] `agents/log_monitor_agent.py`
- [ ] `agents/threat_intelligence_agent.py`
- [ ] `agents/vulnerability_scanner_agent.py`
- [ ] `agents/incident_response_agent.py`
- [ ] `agents/policy_checker_agent.py`

## Upload Steps

### Step 1: Create Space
- [ ] Go to https://huggingface.co/spaces
- [ ] Click "Create new Space"
- [ ] Name: `cybersecurity-multi-agent-system`
- [ ] SDK: **Streamlit**
- [ ] Visibility: **Public**
- [ ] Click "Create Space"

### Step 2: Upload Core Files
- [ ] Click "Files and versions" tab
- [ ] Click "Add file" → "Upload files"
- [ ] Upload `app.py`
- [ ] Upload `coordinator_langgraph.py`
- [ ] Upload `config.json`

### Step 3: Upload & Rename Config Files
- [ ] Upload `requirements_hf.txt`
- [ ] Click on file → "Edit" → Rename to `requirements.txt` → "Commit"
- [ ] Upload `README_HF.md`
- [ ] Click on file → "Edit" → Rename to `README.md` → "Commit"

### Step 4: Create Agents Folder
- [ ] Click "Add file" → "Create new file"
- [ ] Type path: `agents/__init__.py`
- [ ] Copy content from local file
- [ ] Paste and "Commit new file"

### Step 5: Upload Agent Files
- [ ] Click on `agents/` folder
- [ ] Click "Add file" → "Upload files"
- [ ] Upload all 6 remaining agent files:
  - [ ] `base_agent.py`
  - [ ] `log_monitor_agent.py`
  - [ ] `threat_intelligence_agent.py`
  - [ ] `vulnerability_scanner_agent.py`
  - [ ] `incident_response_agent.py`
  - [ ] `policy_checker_agent.py`

### Step 6: Verify Files
- [ ] Check root level has 5 files:
  - [ ] `app.py`
  - [ ] `coordinator_langgraph.py`
  - [ ] `config.json`
  - [ ] `requirements.txt` ✅ (renamed)
  - [ ] `README.md` ✅ (renamed)
- [ ] Check `agents/` folder has 7 files:
  - [ ] All agent files present

### Step 7: Build & Test
- [ ] Go to "Logs" tab
- [ ] Wait for build (2-5 minutes)
- [ ] See "Your app is ready!" message
- [ ] Go to "App" tab
- [ ] Click "Initialize System"
- [ ] Run demo analysis
- [ ] Check results!

## Critical File Names (Must Be Exact!)

- ✅ `app.py` (not `app_streamlit.py`)
- ✅ `requirements.txt` (not `requirements_hf.txt`)
- ✅ `README.md` (not `README_HF.md` or `readme.md`)

## Common Issues to Avoid

- ❌ Forgetting to rename `requirements_hf.txt`
- ❌ Forgetting to rename `README_HF.md`
- ❌ Uploading files to wrong location
- ❌ Missing agents folder
- ❌ Wrong file names

## Success Indicators

✅ All 12 files uploaded
✅ File names are correct
✅ Build completes successfully
✅ App loads without errors
✅ Can initialize system
✅ Can run analysis
✅ Can view results

---

**Print this checklist and check off items as you upload! 📋**

