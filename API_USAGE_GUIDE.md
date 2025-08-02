# 🔑 API Usage Guide for Medical Avatar System

## 📋 Overview

This guide explains how to set up and use external APIs to enhance your Medical Avatar System with AI-powered features, real-time medicine data, and advanced medical analysis.

## 🚀 Quick Start

### Step 1: Setup API Keys
```bash
# Run the setup script
python setup_api_keys.py

# Edit the .env file with your API keys
# (See instructions below for each API)
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Test Setup
```bash
# Test basic functionality
python quick_test.py

# Test API configuration
python test_api_setup.py
```

### Step 4: Run Application
```bash
python app_simple.py
# Access: http://localhost:5000
```

## 🔑 Essential APIs

### 1. OpenAI API (Recommended)
**Purpose**: AI-powered medical text analysis
**Cost**: Pay-per-use ($0.002/1K tokens)
**Setup**: 
1. Go to [OpenAI API Keys](https://platform.openai.com/api-keys)
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)
5. Add to `.env`: `OPENAI_API_KEY=sk-your-key-here`

**Usage in App**:
- **Text Analysis**: Analyze medical reports and symptoms
- **AI Insights**: Get AI-powered medical recommendations
- **Smart Diagnosis**: Enhanced diagnosis suggestions

### 2. FDA API (Free)
**Purpose**: Real-time medicine information database
**Cost**: FREE
**Setup**:
1. Go to [FDA Open Data](https://open.fda.gov/apis/)
2. Register for a free API key
3. Copy the API key
4. Add to `.env`: `FDA_API_KEY=your-key-here`

**Usage in App**:
- **Medicine Details**: Get detailed medicine information
- **Side Effects**: Real-time side effect data
- **Dosage Info**: Official dosage recommendations

### 3. Google Cloud Vision API (Optional)
**Purpose**: Medical image analysis
**Cost**: Free tier available
**Setup**:
1. Go to [Google Cloud Console](https://console.cloud.google.com/apis/credentials)
2. Create a new project
3. Enable Vision API
4. Create credentials (API key)
5. Add to `.env`: `GOOGLE_CLOUD_API_KEY=your-key-here`

**Usage in App**:
- **Image Analysis**: Analyze medical images
- **Symptom Detection**: Visual symptom recognition
- **Document Processing**: Process medical documents

## 🎯 Where to Use APIs in the Application

### 1. Dashboard (`/`)
- **Add Patient**: Uses internal APIs
- **View Patients**: Basic functionality (no external APIs needed)

### 2. Patient Avatar (`/patient/<id>`)
- **Medicine Search**: Enhanced with FDA API data
- **AI Analysis**: Uses OpenAI API for text analysis
- **Simulation**: Enhanced with real medicine data

### 3. API Endpoints

#### Core Endpoints (Work without external APIs):
- `GET /` - Dashboard
- `GET /patient/<id>` - Patient avatar
- `GET /api/search_medicines` - Basic medicine search
- `POST /api/simulate_medicine` - Basic simulation
- `POST /api/add_medical_report` - Add reports
- `GET /api/avatar_state/<id>` - Get avatar state

#### Enhanced Endpoints (Require API keys):
- `POST /api/analyze_medical_text` - AI text analysis (OpenAI)
- `GET /api/get_medicine_details/<name>` - FDA medicine info
- `GET /api/validate_api_keys` - Validate API configuration

## 🔧 API Integration Examples

### 1. AI Text Analysis
```javascript
// In avatar.html - Analyze medical text
fetch('/api/analyze_medical_text', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text: "Patient has fever and headache" })
})
.then(response => response.json())
.then(data => {
    if (data.success) {
        console.log('AI Analysis:', data.analysis);
    }
});
```

### 2. FDA Medicine Data
```javascript
// Get detailed medicine information
fetch('/api/get_medicine_details/aspirin')
.then(response => response.json())
.then(data => {
    if (data.success) {
        console.log('Medicine Info:', data.medicine_info);
    }
});
```

### 3. API Validation
```javascript
// Check API key status
fetch('/api/validate_api_keys')
.then(response => response.json())
.then(data => {
    console.log('API Status:', data.message);
});
```

## 🎮 How to Test API Features

### 1. Test Basic Functionality
```bash
python quick_test.py
```

### 2. Test API Configuration
```bash
python test_api_setup.py
```

### 3. Test Individual APIs

#### Test OpenAI API:
1. Add your OpenAI API key to `.env`
2. Go to patient avatar page
3. Add a medical report with detailed symptoms
4. Check for AI analysis results

#### Test FDA API:
1. Add your FDA API key to `.env`
2. Search for medicines in the avatar page
3. Click on medicine details
4. Check for enhanced medicine information

### 4. Browser Testing
1. Open browser developer tools (F12)
2. Go to Network tab
3. Perform actions in the app
4. Check API calls and responses

## 🔍 Troubleshooting

### Common Issues:

#### 1. "API keys not configured" message
**Solution**: 
- Run `python setup_api_keys.py`
- Edit `.env` file with your API keys
- Restart the application

#### 2. "OpenAI API error"
**Solution**:
- Check API key format (should start with `sk-`)
- Verify account has credits
- Check rate limits

#### 3. "FDA API error"
**Solution**:
- Register for free FDA API key
- Check API key format
- Verify medicine name spelling

#### 4. Buttons not working
**Solution**:
- Check browser console for JavaScript errors
- Ensure all static files are loaded
- Verify Flask app is running

### Debug Steps:
1. **Check Dependencies**: `pip install -r requirements.txt`
2. **Test Setup**: `python quick_test.py`
3. **Check API Keys**: `python test_api_setup.py`
4. **Browser Console**: Check for JavaScript errors
5. **Flask Logs**: Check terminal for Python errors

## 📊 API Usage Monitoring

### Check API Status:
```bash
# Test API configuration
curl http://localhost:5000/api/validate_api_keys
```

### Monitor Usage:
- **OpenAI**: Check usage in OpenAI dashboard
- **FDA**: Free tier, no monitoring needed
- **Google Cloud**: Check Google Cloud Console

## 🚀 Advanced Features

### 1. Custom API Integration
Add new APIs in `api_services.py`:
```python
def your_custom_api_call(self, data):
    # Your custom API logic here
    pass
```

### 2. Enhanced Medicine Simulation
The system can integrate with:
- **Epic EHR**: Hospital system integration
- **FHIR**: Healthcare data standards
- **Azure Cognitive**: Alternative AI analysis

### 3. Real-time Updates
APIs enable:
- Live medicine data updates
- Real-time AI analysis
- Dynamic avatar state changes

## 💡 Tips for Best Results

1. **Start with FDA API** (free) for medicine data
2. **Add OpenAI API** for AI features
3. **Test thoroughly** before production use
4. **Monitor API costs** (especially OpenAI)
5. **Keep API keys secure** (never commit to version control)

## 🆘 Support

If you encounter issues:
1. Check this guide first
2. Run the test scripts
3. Check browser console for errors
4. Verify API key configuration
5. Test with minimal API keys first

---

**Note**: The system works perfectly without external APIs, but adding them significantly enhances the medical analysis and simulation capabilities! 