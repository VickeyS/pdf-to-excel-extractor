# PDF to Excel Extractor - Web UI

A modern web application for extracting marksheet data from PDF files and exporting them to Excel format.

## Features

✨ **User-Friendly Interface**
- Drag and drop PDF upload
- Multiple file support
- Real-time progress tracking
- Responsive design for all devices

🚀 **Powerful Backend**
- Batch PDF processing
- Automatic data extraction
- Excel generation with course-based column naming
- Error handling and detailed feedback

📊 **Smart Data Organization**
- One row per student
- Course details using subject names (e.g., `course_code_Project II`)
- SPI, CGPA, and class information
- Comprehensive student metadata

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│         Frontend (Netlify Static Hosting)                │
│  - HTML/CSS/JS UI                                        │
│  - File upload & drag-drop                               │
│  - Progress tracking                                     │
└────────────────┬────────────────────────────────────────┘
                 │ API Calls
                 │
┌────────────────▼────────────────────────────────────────┐
│         Backend API (Flask - Render/Railway)            │
│  - /api/extract - Process PDFs                           │
│  - /api/health - Health check                            │
│  - /api/info - Service info                              │
└──────────────────────────────────────────────────────────┘
```

## Deployment Guide

### Step 1: Deploy Frontend on Netlify

1. **Create a GitHub repository:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/pdf-extractor.git
   git push -u origin main
   ```

2. **Connect to Netlify:**
   - Go to [netlify.com](https://www.netlify.com)
   - Click "New site from Git"
   - Select your GitHub repository
   - Deploy settings:
     - Build command: `echo 'Static site'`
     - Publish directory: `.` (or leave default)
   - Click "Deploy site"

3. **Configure environment:**
   - In Netlify dashboard: Settings → Build & deploy → Environment
   - Add: `API_URL` = Your backend API URL (e.g., `https://pdf-extractor-api.onrender.com`)

### Step 2: Deploy Backend on Render

1. **Create a Render account** at [render.com](https://www.render.com)

2. **Create a new Web Service:**
   - Click "New" → "Web Service"
   - Connect your GitHub repository
   - Settings:
     - **Name:** `pdf-extractor-api`
     - **Environment:** Python 3
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `gunicorn app:app`
     - **Plan:** Free tier (sufficient for low traffic)

3. **Add environment variables:**
   - Go to Environment section
   - Add if needed: `FLASK_ENV=production`

4. **Deploy:**
   - Click "Create Web Service"
   - Wait for deployment to complete
   - Note the URL (e.g., `https://pdf-extractor-api.onrender.com`)

5. **Update Netlify environment:**
   - Go back to Netlify settings
   - Update `API_URL` with your Render URL
   - Trigger a rebuild

### Step 3: Alternative Backend Deployment (Railway)

1. **Using Railway:**
   - Go to [railway.app](https://railway.app)
   - Click "Start a New Project"
   - Select "Deploy from GitHub"
   - Connect your repository
   - Railway auto-detects Python and deploys

2. **Configuration:**
   - Set `PORT` environment variable to ensure it listens correctly
   - Should be automatic for Flask apps

## Local Development

### Frontend Setup

```bash
# Navigate to web-ui directory
cd web-ui

# For local testing, start a simple HTTP server
python -m http.server 8000

# Open http://localhost:8000
```

### Backend Setup

```bash
# Navigate to web-ui directory
cd web-ui

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run development server
python app.py

# API will be available at http://localhost:5000
```

### Testing the API

```bash
# Health check
curl http://localhost:5000/api/health

# Service info
curl http://localhost:5000/api/info

# Upload and process PDFs
curl -X POST -F "files=@sample.pdf" http://localhost:5000/api/extract
```

## API Endpoints

### GET /api/health
Health check endpoint
- **Response:** `{ "status": "healthy", "service": "PDF to Excel Extractor" }`

### GET /api/info
Service information
- **Response:** Service metadata and supported formats

### POST /api/extract
Process PDF files
- **Request:** Multipart form with file uploads
- **Response:** Excel file (XLSX format)
- **Parameters:**
  - `files`: Multiple PDF files (form-data)

## File Structure

```
web-ui/
├── index.html          # Main UI (frontend)
├── app.py              # Flask API server (backend)
├── requirements.txt    # Python dependencies
├── netlify.toml        # Netlify configuration
└── README.md           # This file
```

## Features in Detail

### Upload Methods
- **Click to browse:** Click the upload area to select files
- **Drag and drop:** Drag PDF files directly into the upload area
- **Bulk upload:** Select multiple files at once

### Processing
- Supports unlimited PDFs per batch
- Automatic data extraction from PDF marksheets
- Course information organized by subject name
- Error reporting for failed files

### Download
- Automatically triggers download after processing
- File named with timestamp: `marksheets_XXXXXXXXX.xlsx`
- One row per student with all course data

## Column Structure in Excel

### Standard Columns
- Enrollment No
- Name
- Program
- Specialization
- Exam Period
- Semester
- SPI
- CGPA
- Class

### Course Columns (repeated for each course)
- `course_code_[Subject Name]`
- `course_title_[Subject Name]`
- `credit_[Subject Name]`
- `cce_[Subject Name]`
- `see_t_[Subject Name]`
- `see_p_[Subject Name]`
- `final_grade_[Subject Name]`

### Example
For a student with courses "Project II" and "Mobile Computing":
- `course_code_Project II`
- `course_title_Project II`
- `course_code_Mobile Computing & App Development`
- `course_title_Mobile Computing & App Development`
- etc.

## Troubleshooting

### "CORS Error" when uploading
- Ensure backend URL is correctly set in `API_URL` environment variable
- Backend must have `flask-cors` enabled (already included)

### Backend returns 400 "No files provided"
- Ensure files are being sent as multipart form data
- Check that files are valid PDF format

### Download doesn't start
- Check browser console for errors (F12)
- Verify backend API is responding
- Ensure backend has sufficient disk space

### Render backend keeps restarting
- Check Render logs for errors
- Free tier has 30-minute idle timeout (normal behavior)
- Consider upgrading to paid tier for production

## Performance Notes

- **Rendering:** First page load: ~2-3 seconds
- **Processing:** ~1-2 seconds per PDF (depends on file size)
- **Download:** Instant after processing
- **Concurrent users:** Free tier supports ~50-100 concurrent connections
- **Rate limiting:** None on free tier (can add if needed)

## Security Considerations

- All file uploads are temporary and deleted after processing
- No data is stored permanently on servers
- HTTPS enforced in production
- CORS configured for origin validation
- Input validation on file types

## Future Enhancements

- [ ] Drag-and-drop area improvements
- [ ] Support for additional PDF formats
- [ ] Batch scheduling via email
- [ ] Historical processing logs
- [ ] Custom column mapping
- [ ] Direct Google Sheets export
- [ ] API authentication tokens
- [ ] User accounts and project management

## License

MIT License - Feel free to use and modify

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review server logs (Render/Railway dashboard)
3. Check browser console (F12) for client-side errors
4. Create an issue in the GitHub repository

## Quick Deploy Links

- [![Deploy to Netlify](https://www.netlify.com/img/deploy/button.svg)](https://app.netlify.com/start)
- [![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://dashboard.render.com/select-repo)

---

**Happy extracting! 📊✨**
