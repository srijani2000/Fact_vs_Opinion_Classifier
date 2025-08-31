# Fact vs Opinion Classifier

A web application that uses Google Gemini AI to classify statements as facts or opinions. Built with Flask and featuring an interactive quiz mode to test critical thinking skills.

## Features

- **AI-Powered Classification**: Uses Google Gemini AI to analyze statements

- **Beautiful UI**: Modern design with brown and black color scheme
- **Real-time Analysis**: Get instant classification with detailed reasoning
- **Responsive Design**: Works on desktop and mobile devices

## Screenshots

- Home page with statement input form
- Quiz mode with interactive questions
- Results display with AI reasoning
- Score tracking and detailed feedback

## Prerequisites

- Python 3.7 or higher
- Google Gemini API key (free tier available)

## Installation

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd fact-vs-opinion-classifier
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key

### Step 4: Configure API Key

**For detailed setup instructions, see `API_KEY_SETUP.md`**

Option 1: Set environment variable (recommended)
```bash
# Windows
set GEMINI_API_KEY=your_api_key_here

# Linux/Mac
export GEMINI_API_KEY=your_api_key_here
```

Option 2: Create .env file
```bash
# Create .env file and add: GEMINI_API_KEY=your_api_key_here
```

Option 3: Direct assignment (for development only)
Replace `YOUR_GEMINI_API_KEY_HERE` in `config.py` with your actual API key.

### Step 5: Run the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Usage

### Home Page
1. Enter any statement in the text area
2. Click "Classify Statement"
3. View the AI's classification and reasoning



## Deployment

### Local Testing
The application is already configured to run on your local machine. Just follow the installation steps above.

### GitHub Deployment

1. **Initialize Git Repository**
```bash
git init
git add .
git commit -m "Initial commit"
```

2. **Create GitHub Repository**
   - Go to GitHub.com
   - Click "New repository"
   - Name it "fact-vs-opinion-classifier"
   - Don't initialize with README (we already have one)

3. **Push to GitHub**
```bash
git remote add origin https://github.com/yourusername/fact-vs-opinion-classifier.git
git branch -M main
git push -u origin main
```

### EC2 Deployment (Free Tier)

#### Step 1: Launch EC2 Instance
1. Go to AWS Console → EC2
2. Click "Launch Instance"
3. Choose "Amazon Linux 2" (free tier eligible)
4. Select "t2.micro" instance type
5. Configure security group to allow HTTP (port 80) and SSH (port 22)
6. Launch and download your key pair (.pem file)

#### Step 2: Connect to EC2
```bash
# Windows (using Git Bash or WSL)
ssh -i your-key.pem ec2-user@your-ec2-public-ip

# Linux/Mac
chmod 400 your-key.pem
ssh -i your-key.pem ec2-user@your-ec2-public-ip
```

#### Step 3: Install Dependencies
```bash
# Update system
sudo yum update -y

# Install Python 3 and pip
sudo yum install python3 python3-pip -y

# Install Git
sudo yum install git -y
```

#### Step 4: Clone and Setup Application
```bash
# Clone your repository
git clone https://github.com/yourusername/fact-vs-opinion-classifier.git
cd fact-vs-opinion-classifier

# Install Python dependencies
pip3 install -r requirements.txt

# Set environment variable
export GEMINI_API_KEY=your_api_key_here
```

#### Step 5: Run Application
```bash
# Run the application
python3 app.py
```

The application will be available at `http://your-ec2-public-ip:5000`

#### Step 6: Make it Persistent (Optional)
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

## Project Structure

```
fact-vs-opinion-classifier/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── templates/
    ├── base.html        # Base template with styling
    └── index.html       # Home page template
```

## API Endpoints

- `GET /` - Home page
- `POST /classify` - Classify a statement (JSON)


## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues:
1. Check that your API key is correctly set
2. Ensure all dependencies are installed
3. Verify your internet connection
4. Check the browser console for JavaScript errors

## Future Enhancements

- User authentication and progress tracking
- More quiz questions and categories
- Export results functionality
- Mobile app version
- Multi-language support
