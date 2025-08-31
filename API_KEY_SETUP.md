# 🔐 Secure API Key Setup Guide

This guide shows you how to set up your Gemini API key securely without exposing it in your GitHub repository.

## 🚨 IMPORTANT: Keep Your API Key Private!

**Never commit your API key to GitHub!** This guide shows you secure methods to set it up.

## 📋 Step 1: Get Your Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key (starts with "AIza...")

## 🔧 Step 2: Choose Your Setup Method

### Method 1: Environment Variable (Recommended)

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="AIzaSyYourActualKeyHere"
```

**Windows (Command Prompt):**
```cmd
set GEMINI_API_KEY=AIzaSyYourActualKeyHere
```

**Linux/Mac:**
```bash
export GEMINI_API_KEY=AIzaSyYourActualKeyHere
```

**To make it permanent (Windows):**
```cmd
setx GEMINI_API_KEY "AIzaSyYourActualKeyHere"
```

### Method 2: .env File (Also Recommended)

1. Copy the template file:
   ```bash
   copy env_template.txt .env
   ```

2. Edit the `.env` file and replace `your_actual_api_key_here` with your real API key:
   ```
   GEMINI_API_KEY=AIzaSyYourActualKeyHere
   SECRET_KEY=your-secret-key-here
   ```

### Method 3: Direct Assignment (For Development Only)

Edit `config.py` and replace the line:
```python
GEMINI_API_KEY = 'YOUR_GEMINI_API_KEY_HERE'
```

With:
```python
GEMINI_API_KEY = 'AIzaSyYourActualKeyHere'
```

⚠️ **Warning**: This method is less secure and should only be used for development.

## ✅ Step 3: Test Your Setup

Run the test script to verify everything works:
```bash
python test_app.py
```

## 🚀 Step 4: Run Your Application

```bash
python app.py
```

## 🔒 Security Checklist

Before uploading to GitHub, ensure:

- ✅ Your API key is NOT in any committed files
- ✅ The `.env` file is in your `.gitignore`
- ✅ You're using environment variables or `.env` file
- ✅ No API keys are visible in your code

## 🛡️ What's Protected

The following files are automatically ignored by Git:
- `.env` (your actual API key file)
- `*.key` (any key files)
- `*.pem` (certificate files)
- `secrets.json` (secret files)
- `config_secret.py` (secret config files)

## 🔍 Verify Your Setup

Check if your API key is set:
```bash
# Windows
echo $env:GEMINI_API_KEY

# Linux/Mac
echo $GEMINI_API_KEY
```

## 🚨 Troubleshooting

**If you get "No Gemini API key found" error:**

1. Check if environment variable is set:
   ```bash
   echo $env:GEMINI_API_KEY  # Windows
   echo $GEMINI_API_KEY      # Linux/Mac
   ```

2. Verify your `.env` file exists and has the correct format:
   ```
   GEMINI_API_KEY=AIzaSyYourActualKeyHere
   ```

3. Make sure your API key starts with "AIza"

## 📝 For Production Deployment

When deploying to EC2 or other servers:

1. Set environment variables on the server
2. Never commit API keys to version control
3. Use secure secret management services when available

## 🎯 Quick Setup Commands

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="AIzaSyYourActualKeyHere"
python test_app.py
python app.py
```

**Linux/Mac:**
```bash
export GEMINI_API_KEY=AIzaSyYourActualKeyHere
python test_app.py
python app.py
```

---

**Remember: Keep your API key secret and never share it publicly! 🔐**


