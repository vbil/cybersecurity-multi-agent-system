# 🚀 START HERE - Deploy to Hugging Face

## Quick Start (5 Steps)

### 1️⃣ Go to Hugging Face
👉 https://huggingface.co/spaces
👉 Click "Create new Space"

### 2️⃣ Create Space
- Name: `cybersecurity-multi-agent-system`
- SDK: **Streamlit** ⭐
- Visibility: **Public**
- Click "Create Space"

### 3️⃣ Upload Files
Go to "Files and versions" tab:

**Upload these files:**
- `app.py`
- `coordinator_langgraph.py`
- `config.json`
- `requirements_hf.txt` → **Rename to** `requirements.txt`
- `README_HF.md` → **Rename to** `README.md`

**Create agents folder:**
- Click "Add file" → "Create new file"
- Type: `agents/__init__.py`
- Paste content, commit

**Upload agent files:**
- Go to `agents/` folder
- Upload all 6 agent files

### 4️⃣ Wait for Build
- Go to "Logs" tab
- Wait 2-5 minutes
- See "Your app is ready!"

### 5️⃣ Test Your App
- Go to "App" tab
- Click "Initialize System"
- Run demo analysis
- Check results!

---

## 📚 Detailed Guides

- **`DEPLOY_STEPS.md`** - Step-by-step deployment
- **`HOW_TO_UPLOAD_FILES.md`** - Detailed upload instructions
- **`UPLOAD_CHECKLIST.md`** - Printable checklist

---

## ✅ Pre-Deployment Check

Run this to verify files:
```bash
./test_local.sh
```

Or manually:
```bash
streamlit run app.py
```

If it works locally, it will work on Hugging Face!

---

## 🎯 Your App Will Be At:

```
https://your-username-cybersecurity-multi-agent-system.hf.space
```

---

**Ready? Follow `DEPLOY_STEPS.md` for detailed instructions! 🚀**

