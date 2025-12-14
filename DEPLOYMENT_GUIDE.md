# 🚀 Deployment Guide: Hugging Face Spaces

This guide will help you deploy the Cybersecurity Multi-Agent System to Hugging Face Spaces for free.

## Prerequisites

1. **Hugging Face Account** (free)
   - Sign up at: https://huggingface.co/join

2. **Git** (optional, but recommended)
   - For easy updates

## Step-by-Step Deployment

### Method 1: Using Hugging Face Web Interface (Easiest)

1. **Create a New Space**
   - Go to: https://huggingface.co/spaces
   - Click "Create new Space"
   - Fill in:
     - **Name**: `cybersecurity-multi-agent-system` (or your choice)
     - **SDK**: Select **Streamlit**
     - **Visibility**: **Public** (for free hosting)
   - Click "Create Space"

2. **Upload Files**
   - In your Space, go to "Files and versions" tab
   - Click "Add file" → "Upload files"
   - Upload these files:
     - `app.py` (main Streamlit app)
     - `requirements_hf.txt` (rename to `requirements.txt` in HF)
     - `README_HF.md` (rename to `README.md` in HF)
     - All files from `agents/` directory:
       - `agents/__init__.py`
       - `agents/base_agent.py`
       - `agents/log_monitor_agent.py`
       - `agents/threat_intelligence_agent.py`
       - `agents/vulnerability_scanner_agent.py`
       - `agents/incident_response_agent.py`
       - `agents/policy_checker_agent.py`
     - `coordinator_langgraph.py`
     - `config.json` (optional)

3. **Rename Files**
   - Rename `requirements_hf.txt` to `requirements.txt`
   - Rename `README_HF.md` to `README.md`

4. **Wait for Build**
   - Hugging Face will automatically build your Space
   - This takes 2-5 minutes
   - You'll see build logs in the "Logs" tab

5. **Access Your App**
   - Once built, your app will be available at:
     `https://your-username-cybersecurity-multi-agent-system.hf.space`

### Method 2: Using Git (Recommended for Updates)

1. **Initialize Git Repository**
   ```bash
   cd cybersecurity-multi-agent-system
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **Create Space on Hugging Face**
   - Go to: https://huggingface.co/spaces
   - Click "Create new Space"
   - Select **Streamlit** SDK
   - Choose **Public** visibility
   - Click "Create Space"

3. **Connect Git Repository**
   - In your Space settings, find "Repository" section
   - Copy the Git URL (e.g., `https://huggingface.co/spaces/your-username/your-space-name`)

4. **Push Code**
   ```bash
   git remote add origin https://huggingface.co/spaces/your-username/your-space-name
   git push origin main
   ```

5. **Automatic Deployment**
   - Hugging Face will automatically detect the push
   - It will rebuild and deploy your app

## File Structure for Hugging Face

Your Space should have this structure:

```
your-space/
├── app.py                          # Main Streamlit app
├── requirements.txt                # Dependencies (rename from requirements_hf.txt)
├── README.md                       # Space description (rename from README_HF.md)
├── config.json                     # Optional configuration
├── coordinator_langgraph.py        # LangGraph coordinator
└── agents/
    ├── __init__.py
    ├── base_agent.py
    ├── log_monitor_agent.py
    ├── threat_intelligence_agent.py
    ├── vulnerability_scanner_agent.py
    ├── incident_response_agent.py
    └── policy_checker_agent.py
```

## Important Notes

### Requirements File
- Must be named `requirements.txt` (not `requirements_hf.txt`)
- Hugging Face will install these automatically

### README File
- Must be named `README.md` (not `README_HF.md`)
- Used for Space description and metadata

### App File
- Must be named `app.py` for Streamlit SDK
- This is the entry point

### Memory Considerations
- The free tier has memory limits
- The system is designed to be lightweight
- If you hit memory issues, consider:
  - Reducing log buffer sizes
  - Limiting concurrent analyses

## Troubleshooting

### Build Fails

1. **Check Logs**
   - Go to "Logs" tab in your Space
   - Look for error messages

2. **Common Issues**
   - Missing dependencies: Check `requirements.txt`
   - Syntax errors: Test locally first
   - Import errors: Ensure all files are uploaded

### App Doesn't Load

1. **Check App Logs**
   - Go to "Logs" tab
   - Look for runtime errors

2. **Test Locally First**
   ```bash
   streamlit run app.py
   ```

### Memory Issues

1. **Reduce Buffer Sizes**
   - Edit agent configurations
   - Reduce log buffer sizes

2. **Optimize Code**
   - Remove unnecessary caching
   - Clear session state periodically

## Updating Your App

### Using Git (Recommended)
```bash
git add .
git commit -m "Update description"
git push origin main
```

### Using Web Interface
- Go to "Files and versions"
- Upload new files
- Delete old files if needed
- Changes deploy automatically

## Sharing Your App

Once deployed, share your app URL:
```
https://your-username-cybersecurity-multi-agent-system.hf.space
```

You can:
- Share on social media
- Embed in websites
- Use in presentations
- Share with colleagues

## Free Tier Limits

- ✅ Free hosting
- ✅ Public Spaces
- ✅ Automatic HTTPS
- ✅ Persistent storage
- ⚠️ CPU only (no GPU)
- ⚠️ Shared resources
- ⚠️ Memory limits

## Next Steps

1. **Customize**
   - Add your branding
   - Customize colors and styling
   - Add more features

2. **Integrate**
   - Connect to real log sources
   - Add threat intelligence feeds
   - Integrate with security tools

3. **Monitor**
   - Check usage in Space settings
   - Monitor performance
   - Gather user feedback

## Support

- **Hugging Face Docs**: https://huggingface.co/docs/hub/spaces
- **Streamlit Docs**: https://docs.streamlit.io
- **Issues**: Create an issue in your repository

---

**Happy Deploying! 🚀**

