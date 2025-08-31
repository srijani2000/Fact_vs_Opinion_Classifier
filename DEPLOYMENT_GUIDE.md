# 🚀 Complete Deployment Guide: Fact vs Opinion Classifier

This guide will walk you through the complete process from local testing to hosting on EC2.

## 📋 Prerequisites

- Python 3.7 or higher
- Git installed
- AWS account (for EC2 deployment)
- Google account (for Gemini API)

## 🏠 Step 1: Local Testing

### 1.1 Install Dependencies
```bash
pip install -r requirements.txt
```

### 1.2 Get Gemini API Key
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key (starts with "AIza...")

### 1.3 Configure API Key
**Option A: Use Setup Script (Recommended)**
```bash
python setup.py
```

**Option B: Manual Setup**
```bash
# Windows
set GEMINI_API_KEY=your_api_key_here

# Linux/Mac
export GEMINI_API_KEY=your_api_key_here
```

### 1.4 Test the Application
```bash
python test_app.py
```

### 1.5 Run Locally
```bash
python app.py
```
Open http://localhost:5000 in your browser

## 📤 Step 2: GitHub Deployment

### 2.1 Initialize Git Repository
```bash
git init
git add .
git commit -m "Initial commit: Fact vs Opinion Classifier"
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
git remote add origin https://github.com/YOUR_USERNAME/fact-vs-opinion-classifier.git
git branch -M main
git push -u origin main
```

## ☁️ Step 3: EC2 Deployment (Free Tier)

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
   - Click "Next: Configure Instance Details"

5. **Configure Instance**
   - Keep default settings
   - Click "Next: Add Storage"

6. **Add Storage**
   - Keep default 8 GB
   - Click "Next: Add Tags"

7. **Add Tags**
   - Key: `Name`
   - Value: `fact-opinion-classifier`
   - Click "Next: Configure Security Group"

8. **Configure Security Group**
   - Security group name: `fact-classifier-sg`
   - Description: `Security group for fact vs opinion classifier`
   - Add rules:
     - Type: SSH, Port: 22, Source: 0.0.0.0/0
     - Type: HTTP, Port: 80, Source: 0.0.0.0/0
     - Type: Custom TCP, Port: 5000, Source: 0.0.0.0/0
   - Click "Next: Review and Launch"

9. **Review and Launch**
   - Review settings
   - Click "Launch"

10. **Create Key Pair**
    - Select "Create a new key pair"
    - Name: `fact-classifier-key`
    - Download the .pem file
    - **IMPORTANT**: Save this file securely!

### 3.2 Connect to EC2 Instance

**Windows (using Git Bash or WSL):**
```bash
ssh -i fact-classifier-key.pem ec2-user@YOUR_EC2_PUBLIC_IP
```

**Linux/Mac:**
```bash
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

# Install Python dependencies
pip3 install -r requirements.txt

# Set environment variable
export GEMINI_API_KEY=your_api_key_here
```

### 3.5 Test Application on EC2

```bash
# Test the application
python3 test_app.py

# Run the application
python3 app.py
```

The application will be available at `http://YOUR_EC2_PUBLIC_IP:5000`

### 3.6 Make Application Persistent (Optional)

To keep the application running after you disconnect:

```bash
# Install screen
sudo yum install screen -y

# Start a new screen session
screen -S fact-classifier

# Run the application
python3 app.py

# Detach from screen (Ctrl+A, then D)
# To reattach later: screen -r fact-classifier
```

## 🔧 Step 4: Production Setup (Optional)

### 4.1 Install and Configure Nginx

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

### 4.2 Setup Systemd Service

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
ExecStart=/usr/bin/python3 app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable fact-classifier
sudo systemctl start fact-classifier

# Check status
sudo systemctl status fact-classifier
```

## 🧪 Testing Your Deployment

### Local Testing
1. Open http://localhost:5000
2. Enter a statement like "The sun is hot"
3. Click "Classify Statement"
4. Try the Quiz mode

### EC2 Testing
1. Open http://YOUR_EC2_PUBLIC_IP:5000
2. Test the same functionality
3. Verify it works from different devices

## 🔍 Troubleshooting

### Common Issues

1. **API Key Error**
   - Verify your API key is correct
   - Check environment variable is set
   - Ensure API key starts with "AIza"

2. **Port Issues**
   - Check security group allows port 5000
   - Verify no firewall blocking the port

3. **Dependencies Issues**
   - Run `pip3 install -r requirements.txt` again
   - Check Python version (3.7+ required)

4. **Connection Issues**
   - Verify EC2 instance is running
   - Check public IP address
   - Ensure security group allows HTTP traffic

### Useful Commands

```bash
# Check application logs
sudo journalctl -u fact-classifier -f

# Check Nginx logs
sudo tail -f /var/log/nginx/error.log

# Check if port is listening
sudo netstat -tlnp | grep :5000

# Restart application
sudo systemctl restart fact-classifier
```

## 📊 Monitoring and Maintenance

### Regular Tasks
1. Monitor application logs
2. Check EC2 instance health
3. Update dependencies periodically
4. Monitor API usage and costs

### Scaling (Future)
- Use AWS Elastic Beanstalk
- Implement load balancing
- Add auto-scaling groups
- Use RDS for database storage

## 🎉 Success!

Your Fact vs Opinion Classifier is now:
- ✅ Running locally
- ✅ Deployed to GitHub
- ✅ Hosted on EC2
- ✅ Accessible worldwide

**Application URL**: http://YOUR_EC2_PUBLIC_IP:5000

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section
2. Review application logs
3. Verify all prerequisites are met
4. Ensure API key is valid and has quota remaining

---

**Happy Classifying! 🧠✨**
