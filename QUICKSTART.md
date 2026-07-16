# ⚡ Quick Start Guide

Get your PDF to Excel extractor up and running in 5 minutes!

## Prerequisites
- Python 3.10+ installed
- Git (for GitHub deployment)

## Option 1: Local Development (5 minutes)

### Windows Users
```bash
cd web-ui
setup.bat
```

Then in two separate terminals:
```
Terminal 1:
venv\Scripts\activate.bat
python app.py

Terminal 2:
python -m http.server 8000
```

Visit: **http://localhost:8000**

### Mac/Linux Users
```bash
cd web-ui
chmod +x setup.sh
./setup.sh
source venv/bin/activate
```

Then in two separate terminals:
```
Terminal 1:
python app.py

Terminal 2:
python -m http.server 8000
```

Visit: **http://localhost:8000**

## Option 2: Using Docker (2 minutes)

```bash
cd web-ui
docker-compose up
```

Visit: **http://localhost:8000**

## Option 3: Cloud Deployment (10 minutes)

### Step 1: Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/pdf-extractor.git
git push -u origin main
```

### Step 2: Deploy Frontend (Netlify)
1. Go to [netlify.com](https://app.netlify.com/start)
2. Click "New site from Git"
3. Select your repository
4. Click "Deploy"
5. Note your Netlify URL: `https://your-site-name.netlify.app`

### Step 3: Deploy Backend (Render)
1. Go to [render.com](https://render.com)
2. Click "New Web Service"
3. Select your GitHub repo
4. Settings:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Click "Create"
6. Note your API URL: `https://your-api.onrender.com`

### Step 4: Connect Frontend to Backend
1. In Netlify: Settings → Environment variables
2. Add: `API_URL` = Your Render API URL
3. Trigger rebuild

Done! 🎉

## How to Use

1. **Upload PDFs**
   - Click the upload area or drag files
   - Select multiple PDFs

2. **Process**
   - Click "Process PDFs"
   - Wait for extraction

3. **Download**
   - Excel file auto-downloads
   - Contains all student data + courses

## File Structure
```
web-ui/
├── index.html              # Frontend
├── app.py                  # Backend API
├── extract_marksheets.py   # PDF parser
├── requirements.txt        # Python deps
├── README.md              # Full docs
├── Dockerfile             # Docker config
├── docker-compose.yml     # Docker compose
├── setup.bat/sh           # Setup scripts
└── netlify.toml           # Netlify config
```

## Troubleshooting

### "Cannot find module"
- Make sure you ran `setup.bat` or `setup.sh`
- Activate virtual environment first

### "Connection refused" when uploading
- Backend not running: Start Terminal 1 first
- Wrong API URL: Check `API_URL` in environment variables

### "Port 5000 already in use"
- Kill existing process: `lsof -i :5000` (Mac/Linux)
- Or change port in `app.py` line 100

### "No files selected"
- Ensure files are PDFs
- Check file size is > 0 bytes

## Support

- Full documentation: See [README.md](README.md)
- Issues: Check GitHub issues
- Logs: Check browser console (F12) and server logs

---

**Ready? Pick an option above and get started!** 🚀
