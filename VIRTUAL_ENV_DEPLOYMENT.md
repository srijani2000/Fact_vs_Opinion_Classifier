# 🐍 Virtual Environment Deployment Guide

This guide covers deploying your Fact vs Opinion Classifier using virtual environments for both local development and EC2 deployment.

## 📋 Prerequisites

- Python 3.7 or higher
- Git installed
- AWS account (for EC2)
- Google Gemini API key

## 🏠 Step 1: Local Virtual Environment Setup

### 1.1 Create Virtual Environment
```bash
# Navigate to your project directory
cd D:\ERAV4\ERA_Assignments\Assignment_3

# Create virtual environment
python -m venv venv
```

### 1.2 Activate Virtual Environment
```bash
# Windows (PowerShell)
venv\Scripts\activate

# Windows (Command Prompt)
venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate
```

### 1.3 Install Dependencies
```bash
# Install all required packages
pip install -r requirements.txt

# Verify installation
pip list
```

### 1.4 Set API Key and Test
```bash
# Set your API key
$env:GEMINI_API_KEY="AIzaSyYourActualKeyHere"

# Test the application
python app.py
```

## 📤 Step 2: GitHub Deployment

### 2.1 Initialize Git Repository
```bash
# Make sure virtual environment is activated
venv\Scripts\activate

# Initialize git repository
git init

# Add all files (virtual environment will be ignored by .gitignore)
git add .

# Check what will be committed
git status

# Make initial commit
git commit -m "Initial commit: Fact vs Opinion Classifier with virtual environment"
```

### 2.2 Create GitHub Repository
1. Go to [GitHub.com](https://github.com)
2. Click "New repository"
3. Name: `fact-vs-opinion-classifier`
4. Description: "AI-powered fact vs opinion classifier using Flask and Gemini"
5. Make it Public
6. **Don't** initialize with README (we already have one)
7. Click "Create repository"

### 2.3 Push to GitHub
```bash
# Add remote origin
git remote add origin https://github.com/YOUR_USERNAME/fact-vs-opinion-classifier.git

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

## ☁️ Step 3: EC2 Deployment with Virtual Environment

### 3.1 Launch EC2 Instance

1. **Go to AWS Console**
   - Sign in to [AWS Console](https://aws.amazon.com/console/)
   - Navigate to EC2 service

2. **Launch Instance**
   - Click "Launch Instance"
   - Name: `fact-opinion-classifier`

3. **Choose AMI**
   - Select "Amazon Linux 2" (free tier eligible)
   - Architecture: x86

4. **Choose Instance Type**
   - Select "t2.micro" (free tier eligible)

5. **Configure Security Group**
   - Security group name: `fact-classifier-sg`
   - Add rules:
     - Type: SSH, Port: 22, Source: 0.0.0.0/0
     - Type: HTTP, Port: 80, Source: 0.0.0.0/0
     - Type: Custom TCP, Port: 5000, Source: 0.0.0.0/0

6. **Create Key Pair**
   - Name: `fact-classifier-key`
   - Download the .pem file

### 3.2 Connect to EC2
```bash
# Windows (using Git Bash or WSL)
ssh -i fact-classifier-key.pem ec2-user@YOUR_EC2_PUBLIC_IP

# Linux/Mac
chmod 400 fact-classifier-key.pem
ssh -i fact-classifier-key.pem ec2-user@YOUR_EC2_PUBLIC_IP
```

### 3.3 Install Dependencies on EC2
```bash
# Update system
sudo yum update -y

# Install Python 3 and pip
sudo yum install python3 python3-pip -y

# Install Git
sudo yum install git -y

# Install development tools (for some Python packages)
sudo yum groupinstall "Development Tools" -y
```

### 3.4 Clone and Setup Application
```bash
# Clone your repository
git clone https://github.com/YOUR_USERNAME/fact-vs-opinion-classifier.git
cd fact-vs-opinion-classifier

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Set environment variable
export GEMINI_API_KEY=your_api_key_here
```

### 3.5 Test Application on EC2
```bash
# Run the application
python app.py
```

The application will be available at `http://YOUR_EC2_PUBLIC_IP:5000`

### 3.6 Make Application Persistent with Virtual Environment
```bash
# Install screen
sudo yum install screen -y

# Start a new screen session
screen -S fact-classifier

# Activate virtual environment
source venv/bin/activate

# Run the application
python app.py

# Detach from screen (Ctrl+A, then D)
# To reattach later: screen -r fact-classifier
```

## 🔧 Step 4: Production Setup with Virtual Environment

### 4.1 Create Systemd Service with Virtual Environment
```bash
# Create service file
sudo nano /etc/systemd/system/fact-classifier.service
```

Add this configuration:
```ini
[Unit]
Description=Fact vs Opinion Classifier
After=network.target

[Service]
Type=simple
User=ec2-user
WorkingDirectory=/home/ec2-user/fact-vs-opinion-classifier
Environment=GEMINI_API_KEY=your_api_key_here
ExecStart=/home/ec2-user/fact-vs-opinion-classifier/venv/bin/python app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### 4.2 Enable and Start Service
```bash
# Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable fact-classifier
sudo systemctl start fact-classifier

# Check status
sudo systemctl status fact-classifier
```

### 4.3 Install and Configure Nginx
```bash
# Install Nginx
sudo yum install nginx -y

# Start Nginx
sudo systemctl start nginx
sudo systemctl enable nginx

# Configure Nginx
sudo nano /etc/nginx/conf.d/fact-classifier.conf
```

Add this configuration:
```nginx
server {
    listen 80;
    server_name YOUR_EC2_PUBLIC_IP;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Test Nginx configuration
sudo nginx -t

# Reload Nginx
sudo systemctl reload nginx
```

## 🔄 Step 5: Updates and Maintenance

### 5.1 Update Application
```bash
# On EC2, pull latest changes
cd fact-vs-opinion-classifier
git pull origin main

# Activate virtual environment
source venv/bin/activate

# Update dependencies if needed
pip install -r requirements.txt

# Restart service
sudo systemctl restart fact-classifier
```

### 5.2 Check Logs
```bash
# Check application logs
sudo journalctl -u fact-classifier -f

# Check Nginx logs
sudo tail -f /var/log/nginx/error.log
```

## 🧪 Testing Your Deployment

### Local Testing
1. Activate virtual environment: `venv\Scripts\activate`
2. Set API key: `$env:GEMINI_API_KEY="your_key"`
3. Run: `python app.py`
4. Open: http://localhost:5000

### EC2 Testing
1. Open: http://YOUR_EC2_PUBLIC_IP
2. Test fact/opinion classification
3. Verify it works from different devices

## 🔍 Troubleshooting

### Common Issues

1. **Virtual Environment Not Activated**
   ```bash
   # Check if activated (should show venv path)
   which python
   # Should show: /path/to/venv/bin/python
   ```

2. **Dependencies Not Found**
   ```bash
   # Activate virtual environment first
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Permission Issues**
   ```bash
   # Fix permissions
   chmod +x venv/bin/python
   chmod +x venv/bin/activate
   ```

4. **Service Not Starting**
   ```bash
   # Check service logs
   sudo journalctl -u fact-classifier -f
   
   # Check if virtual environment path is correct
   sudo systemctl status fact-classifier
   ```

## 📊 Monitoring

### Useful Commands
```bash
# Check if virtual environment is active
echo $VIRTUAL_ENV

# Check installed packages
pip list

# Check service status
sudo systemctl status fact-classifier

# Check if port is listening
sudo netstat -tlnp | grep :5000
```

## 🎉 Success!

Your application is now:
- ✅ Running in virtual environment locally
- ✅ Deployed to GitHub
- ✅ Hosted on EC2 with virtual environment
- ✅ Accessible worldwide

**Application URL**: http://YOUR_EC2_PUBLIC_IP

---

**Remember: Always activate your virtual environment before running the application! 🐍**
