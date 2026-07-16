# Deployment Checklist

## Before Deploying

### Code Review
- [ ] All files are in `web-ui/` directory
- [ ] `extract_marksheets.py` is present
- [ ] `app.py` imports work correctly
- [ ] `index.html` has no broken links
- [ ] `requirements.txt` is complete

### Local Testing
- [ ] Run `setup.bat` or `./setup.sh`
- [ ] Backend starts: `python app.py`
- [ ] Frontend loads: `python -m http.server 8000`
- [ ] Upload works with test PDFs
- [ ] Excel downloads successfully

### GitHub Setup
- [ ] Repository created on GitHub
- [ ] Files pushed: `git push -u origin main`
- [ ] No errors in git history

## Frontend Deployment (Netlify)

### Step 1: Connect Repository
- [ ] Go to netlify.com
- [ ] Click "New site from Git"
- [ ] Select GitHub account
- [ ] Choose `web-ui` repository
- [ ] Confirm build settings

### Step 2: Configure Build
- [ ] Build command: `echo 'Static site'`
- [ ] Publish directory: `.`
- [ ] Click "Deploy site"

### Step 3: Add Environment
- [ ] Go to Settings → Environment
- [ ] Add `API_URL` = Backend URL
- [ ] Trigger deploy

### Step 4: Verify
- [ ] Site loads at Netlify URL
- [ ] Check file upload works
- [ ] Verify API connection

## Backend Deployment (Render)

### Step 1: Create Web Service
- [ ] Go to render.com
- [ ] Click "New Web Service"
- [ ] Connect GitHub
- [ ] Select `web-ui` directory (or main repo)

### Step 2: Configure Service
- [ ] Name: `pdf-extractor-api`
- [ ] Environment: Python 3
- [ ] Build: `pip install -r web-ui/requirements.txt`
- [ ] Start: `cd web-ui && gunicorn app:app`
- [ ] Plan: Free or Starter

### Step 3: Verify Deployment
- [ ] Build completes without errors
- [ ] Service shows "Live"
- [ ] Health endpoint returns 200

### Step 4: Test API
- [ ] `GET /api/health` returns status
- [ ] `GET /api/info` returns metadata
- [ ] `POST /api/extract` accepts PDFs

## Post-Deployment

### Frontend Updates
- [ ] Update Netlify `API_URL` if backend URL changes
- [ ] Test upload on production URL
- [ ] Check browser console for errors
- [ ] Verify download functionality

### Backend Monitoring
- [ ] Set up logs in Render/Railway
- [ ] Monitor for errors
- [ ] Check API response times
- [ ] Review usage metrics

### Production Verification
- [ ] Test with real PDF files
- [ ] Verify Excel output format
- [ ] Check error handling
- [ ] Confirm all columns present

## Scaling (Optional)

### As Traffic Grows
- [ ] Upgrade Netlify plan if needed
- [ ] Upgrade Render/Railway tier
- [ ] Add caching headers
- [ ] Set up rate limiting

### For Better Performance
- [ ] Enable CDN on Netlify
- [ ] Add Redis caching (if needed)
- [ ] Optimize PDF processing
- [ ] Use async workers

## Maintenance

### Regular Tasks
- [ ] Review error logs weekly
- [ ] Update dependencies monthly
- [ ] Monitor uptime
- [ ] Backup any data

### Updates & Patches
- [ ] Security patches: Immediate
- [ ] Feature updates: As needed
- [ ] Dependencies: Monthly review
- [ ] Documentation: Keep current

## Rollback Procedure

### If Deployment Fails
1. Netlify: Rollback to previous deploy
2. Render: Redeploy previous commit
3. Or: Connect to backup branch

### If API Has Errors
1. Check Render logs for details
2. Deploy fix: `git push` triggers redeploy
3. Verify fix: Test `/api/health` endpoint

## Success Criteria

✅ Frontend loads without errors
✅ Upload interface is responsive
✅ File upload and processing works
✅ Excel download is automatic
✅ No console errors or warnings
✅ API responds < 2 seconds
✅ Service available 99.9% uptime
✅ Users can complete workflow start-to-finish

## Troubleshooting During Deployment

| Issue | Solution |
|-------|----------|
| Build fails on Render | Check requirements.txt for all dependencies |
| CORS error on frontend | Verify API_URL in Netlify environment |
| Uploads timeout | Increase Render start command timeout |
| Files not processing | Check Render logs for PDF parsing errors |
| Download doesn't start | Verify browser allows downloads |
| API 500 errors | Check application logs on Render |

---

**Once all items are checked, your production deployment is complete! 🎉**
