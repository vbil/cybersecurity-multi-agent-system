# 🐳 Deploy Streamlit App Using Docker SDK

## Important Update

**Hugging Face has deprecated Streamlit as a standalone SDK option.**

You now need to use **Docker SDK** with a Streamlit template.

---

## Step 1: Create Space with Docker SDK

1. **Go to:** https://huggingface.co/spaces
2. **Click "Create new Space"**
3. **Fill in:**
   - Space name: `cybersecurity-multi-agent-system`
   - **SDK: Select "Docker"** ⭐ (This is the new way!)
   - Hardware: CPU basic (free)
   - Visibility: Public
4. **Click "Create Space"**

---

## Step 2: Create Dockerfile

Create a file called `Dockerfile` in your Space:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose Streamlit port
EXPOSE 7860

# Run Streamlit
CMD ["streamlit", "run", "app.py", "--server.port", "7860", "--server.address", "0.0.0.0", "--server.headless", "true", "--server.enableXsrfProtection", "false"]
```

**Important:** The `--server.enableXsrfProtection=false` is needed for Hugging Face Spaces.

---

## Step 3: Upload Files

Upload these files to your Space:

### Required Files:
1. ✅ `Dockerfile` (create as shown above)
2. ✅ `app.py`
3. ✅ `requirements.txt` (rename from `requirements_hf.txt`)
4. ✅ `README.md` (rename from `README_HF.md`)
5. ✅ `coordinator_langgraph.py`
6. ✅ `config.json`
7. ✅ All files from `agents/` folder

---

## Step 4: Create Dockerfile Content

**In your Space:**

1. **Click "Add file" → "Create new file"**
2. **Name it:** `Dockerfile` (exact name, no extension)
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

---

## Step 5: Upload All Other Files

Upload all files as before:
- `app.py`
- `requirements.txt` (renamed from `requirements_hf.txt`)
- `README.md` (renamed from `README_HF.md`)
- `coordinator_langgraph.py`
- `config.json`
- All agent files in `agents/` folder

---

## Step 6: Wait for Build

1. **Go to "Logs" tab**
2. **Watch Docker build:**
   - Building Docker image...
   - Installing dependencies...
   - Starting app...
   - "Your app is ready!"
3. **Takes 5-10 minutes** (Docker builds are slower)

---

## Alternative: Use README.md Metadata (Easier!)

Actually, you can still use the README.md metadata approach:

1. **Create Space with Docker SDK**
2. **Upload `README.md` FIRST** (with SDK metadata)
3. **Upload `app.py`**
4. **Hugging Face might auto-detect Streamlit**

But Docker approach is more reliable now.

---

## Updated File Checklist

- [ ] `Dockerfile` (NEW - create this!)
- [ ] `app.py`
- [ ] `requirements.txt` (renamed)
- [ ] `README.md` (renamed)
- [ ] `coordinator_langgraph.py`
- [ ] `config.json`
- [ ] `agents/__init__.py`
- [ ] `agents/base_agent.py`
- [ ] `agents/log_monitor_agent.py`
- [ ] `agents/threat_intelligence_agent.py`
- [ ] `agents/vulnerability_scanner_agent.py`
- [ ] `agents/incident_response_agent.py`
- [ ] `agents/policy_checker_agent.py`

---

## Quick Summary

**New Process:**
1. Create Space with **Docker SDK** (not Streamlit)
2. Create `Dockerfile` with Streamlit command
3. Upload all files
4. Wait for Docker build
5. App runs!

---

**The Dockerfile tells Docker to run Streamlit, so it works the same way! 🚀**

