# 🚀 Deploy to Hugging Face - UPDATED Instructions

## ⚠️ Important Change

**Hugging Face no longer has Streamlit as a direct SDK option.**

You need to use **Docker SDK** instead.

---

## Quick Deployment Steps

### Step 1: Create Space with Docker

1. **Go to:** https://huggingface.co/spaces
2. **Click "Create new Space"**
3. **Select:**
   - Name: `cybersecurity-multi-agent-system`
   - **SDK: Docker** ⭐ (Select this!)
   - Hardware: CPU basic
   - Visibility: Public
4. **Click "Create Space"**

### Step 2: Create Dockerfile

1. **In your Space, click "Add file" → "Create new file"**
2. **Name:** `Dockerfile` (exact name, no extension)
3. **Paste this content:**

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

4. **Click "Commit new file"**

### Step 3: Upload Files

Upload all files:
- `app.py`
- `requirements.txt` (rename from `requirements_hf.txt`)
- `README.md` (rename from `README_HF.md`)
- `coordinator_langgraph.py`
- `config.json`
- All files from `agents/` folder

### Step 4: Wait for Build

- Go to "Logs" tab
- Wait 5-10 minutes (Docker builds take longer)
- See "Your app is ready!"

### Step 5: Test Your App

- Go to "App" tab
- Test all features!

---

## What Changed?

**Old way:** Select Streamlit SDK directly
**New way:** Select Docker SDK + Dockerfile with Streamlit

**Result:** Same app, just different deployment method!

---

## Files You Need

✅ `Dockerfile` (NEW - I've created this for you!)
✅ `app.py`
✅ `requirements.txt`
✅ `README.md`
✅ `coordinator_langgraph.py`
✅ `config.json`
✅ All agent files

---

## I've Created the Dockerfile!

I've created `Dockerfile` in your project. Just upload it along with other files!

---

**Follow these updated steps and your app will deploy! 🚀**

