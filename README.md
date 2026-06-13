# 🤖 Smart Interview Prep Assistant

An AI-powered dynamic interview preparation tool that leverages Google's Gemini AI to generate personalized study materials, quizzes, coding problems, and interview questions across any domain.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-brightgreen)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red)
![License](https://img.shields.io/badge/license-MIT-green)

---

## 📋 Table of Contents
- [Features](#-features)
- [Demo](#-demo)
- [Technology Stack](#-technology-stack)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [API Integration](#-api-integration)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

### 🎯 Core Features
- **Multi-Domain Support**: Generate content for any subject (Python, Java, Data Science, DevOps, CAT Quant, etc.)
- **4 Content Types**:
  - 📝 Interview Questions
  - ✅ Model Answers
  - 💻 Coding Problems
  - 🎓 Quiz (MCQs)
- **3 Difficulty Levels**: Easy, Medium, Hard
- **Two-Partition UI**:
  - Left: Configuration panel and AI chat interface
  - Right: Generated content display
- **Interactive Chat**: Ask follow-up questions about generated content
- **Download Feature**: Save generated content as text files
- **Persistent Session**: Maintains chat history and generated content

### 🚀 Advanced Features
- Context-aware AI responses
- Real-time content generation
- Responsive wide-layout design
- Session state management
- Chat history tracking

---

## 🎥 Demo

### User Interface Layout
```
┌─────────────────────────────────────────────────────────────┐
│            🤖 Smart Interview Prep Assistant                │
├──────────────────────────┬──────────────────────────────────┤
│  📝 Configuration & Chat │  📘 Generated Content            │
│                          │                                  │
│  Domain: [Input]         │  ┌────────────────────────────┐ │
│  Difficulty: [Dropdown]  │  │                            │ │
│  Content Type: [Radio]   │  │   Generated Quiz/          │ │
│  [Generate Content 🚀]   │  │   Questions/Problems       │ │
│                          │  │   displayed here           │ │
│  ─────────────────────   │  │                            │ │
│  💬 Chat with AI         │  └────────────────────────────┘ │
│  ┌────────────────────┐  │  [📥 Download Content]          │
│  │ Chat History       │  │                                  │
│  │                    │  │                                  │
│  └────────────────────┘  │                                  │
│  [Ask a question...]     │                                  │
└──────────────────────────┴──────────────────────────────────┘
```

---

## 🛠 Technology Stack

### Frontend
- **Streamlit** (v1.28+): Web framework for creating the UI
  - Session state management
  - Two-column layout
  - Chat interface
  - File downloads

### AI/Backend
- **Google Generative AI (Gemini)** (v0.8.6+): Core AI engine
  - Model: `gemini-flash-latest`
  - Natural language processing
  - Content generation

### Language & Environment
- **Python** (3.8+): Primary programming language
- **Virtual Environment**: Isolated dependency management

### Additional Libraries
- **protobuf**: Protocol buffers for API communication
- **requests**: HTTP library for API calls
- **python-dotenv**: Environment variable management

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────┐
│                    User Interface                   │
│                    (Streamlit)                      │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│              Session State Manager                  │
│  • generated_content                                │
│  • chat_history                                     │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│              Prompt Builder Engine                  │
│  • build_prompt(domain, difficulty, content_type)   │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│           Google Gemini AI Integration              │
│  • generate_content(prompt)                         │
│  • Model: gemini-flash-latest                       │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│                 Response Handler                    │
│  • Display in right partition                       │
│  • Update chat history                              │
│  • Enable download                                  │
└─────────────────────────────────────────────────────┘
```

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Google Gemini API Key

### Step-by-Step Setup

#### 1. Clone or Download the Project
```bash
cd "C:\Users\YourName\Desktop"
mkdir "Smart Interview Prep Assistant"
cd "Smart Interview Prep Assistant"
```

#### 2. Create Virtual Environment
```powershell
# Create virtual environment
python -m venv myenv

# Activate virtual environment
# On Windows PowerShell:
.\myenv\Scripts\Activate.ps1

# On Windows Command Prompt:
.\myenv\Scripts\activate.bat

# On macOS/Linux:
source myenv/bin/activate
```

#### 3. Install Dependencies
```powershell
pip install -r requirements.txt
```

Expected output:
```
Successfully installed streamlit-1.28.0 google-generativeai-0.8.6 ...
```

#### 4. Verify Installation
```powershell
pip list
```

You should see:
- streamlit
- google-generativeai
- protobuf
- requests
- and other dependencies

---

## 🔐 Configuration

### Setting Up Gemini API Key

#### Option 1: Using Streamlit Secrets (Recommended for Production)

1. Create a `.streamlit` folder in your project directory:
```powershell
mkdir .streamlit
```

2. Create `secrets.toml` file inside `.streamlit` folder:
```powershell
New-Item -Path ".streamlit\secrets.toml" -ItemType File
```

3. Add your API key to `secrets.toml`:
```toml
GEMINI_API_KEY = "your-actual-api-key-here"
```

4. Add `.streamlit/` to `.gitignore` to keep your API key secure:
```
.streamlit/
```

#### Option 2: Using Environment Variables

1. Create a `.env` file:
```env
GEMINI_API_KEY=your-actual-api-key-here
```

2. Load in your code (modify `app.py` if using this method):
```python
from dotenv import load_dotenv
import os

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
```

### Getting Your Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key
5. Paste it in your `secrets.toml` or `.env` file

---

## 🚀 Usage

### Running the Application

1. Make sure your virtual environment is activated:
```powershell
.\myenv\Scripts\Activate.ps1
```

2. Run the Streamlit app:
```powershell
streamlit run app.py
```

3. The app will open in your default browser at:
```
http://localhost:8501
```

### Using the Application

#### Left Panel: Configuration & Chat
1. **Enter Domain**: Type the subject (e.g., "Python", "Machine Learning")
2. **Select Difficulty**: Choose Easy, Medium, or Hard
3. **Choose Content Type**: Select from:
   - Interview Questions
   - Model Answers
   - Coding Problems
   - Quiz (MCQs)
4. **Click "Generate Content 🚀"**
5. **Chat with AI**: Ask follow-up questions in the chat box

#### Right Panel: Generated Content
- View generated content in a scrollable container
- Download content using the "📥 Download Content" button
- Content is saved as: `{domain}_{content_type}_{difficulty}.txt`

### Example Workflow

1. **Input**:
   - Domain: "Python"
   - Difficulty: "Medium"
   - Content Type: "Quiz (MCQs)"

2. **Generate**: Click the button

3. **Output**: Receive 5 MCQs about Python with 4 options each

4. **Chat**: Ask "Explain the answer to question 3"

5. **Download**: Save the quiz for later review

---

## 📁 Project Structure

```
Smart Interview Prep Assistant/
│
├── app.py                          # Main application file
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
│
├── .streamlit/                     # Streamlit configuration (create this)
│   └── secrets.toml               # API keys (DO NOT commit)
│
├── myenv/                          # Virtual environment (auto-generated)
│   ├── Scripts/                   # Executable scripts
│   ├── Lib/                       # Installed packages
│   └── Include/                   # Header files
│
└── .gitignore                      # Git ignore file (create this)
```

### Key Files

#### `app.py`
- Main application logic
- UI layout and components
- AI integration
- Session state management

#### `requirements.txt`
- Lists all Python dependencies
- Used for reproducible installations

#### `.streamlit/secrets.toml`
- Stores sensitive configuration (API keys)
- Never commit to version control

---

## 🧠 How It Works

### 1. Configuration Phase
```python
# User selects domain, difficulty, and content type
domain = "Python"
difficulty = "Medium"
content_type = "Quiz (MCQs)"
```

### 2. Prompt Building
```python
def build_prompt(domain, difficulty, content_type):
    # Constructs specific prompts based on selections
    # Example: "Generate Medium level MCQ quiz for Python..."
    return formatted_prompt
```

### 3. AI Generation
```python
def generate_content(prompt):
    # Sends prompt to Gemini AI
    response = model.generate_content(prompt)
    return response.text
```

### 4. Display & Interaction
```python
# Stores in session state
st.session_state.generated_content = output

# Displays in right partition
st.markdown(st.session_state.generated_content)
```

### 5. Chat Functionality
```python
# Context-aware chat
chat_prompt = f"""
Previous context: {st.session_state.generated_content}
User question: {user_message}
Provide a helpful response...
"""
```

---

## 🔌 API Integration

### Gemini AI Configuration
```python
import google.generativeai as genai

# Configure API
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

# Initialize model
model = genai.GenerativeModel("models/gemini-flash-latest")

# Generate content
response = model.generate_content(prompt)
```

### Model Details
- **Model**: `gemini-flash-latest`
- **Provider**: Google Generative AI
- **Capabilities**:
  - Text generation
  - Context understanding
  - Multi-turn conversations
  - Structured output

---

## 🐛 Troubleshooting

### Common Issues and Solutions

#### 1. Import Error: `google.generativeai` not found
```powershell
# Solution: Reinstall the package
pip uninstall google-generativeai
pip install google-generativeai>=0.8.6
```

#### 2. API Key Error
```
Error: API key not valid
```
**Solution**: 
- Check `secrets.toml` exists in `.streamlit/` folder
- Verify API key is correct
- Ensure no extra spaces in the key

#### 3. Streamlit Not Found
```powershell
# Solution: Ensure virtual environment is activated
.\myenv\Scripts\Activate.ps1
pip install streamlit
```

#### 4. Port Already in Use
```
Error: Port 8501 is already in use
```
**Solution**:
```powershell
# Use a different port
streamlit run app.py --server.port 8502
```

#### 5. Module Not Found Errors
```powershell
# Solution: Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

#### 6. Virtual Environment Not Activating
**On Windows PowerShell** (execution policy issue):
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\myenv\Scripts\Activate.ps1
```

---

## 🔄 Development Workflow

### Making Changes

1. **Modify `app.py`**:
   - Edit the file with your changes
   - Save the file

2. **Streamlit Auto-Reload**:
   - Streamlit detects changes automatically
   - Click "Rerun" in the browser
   - Or press `R` key in the terminal

3. **Test Changes**:
   - Verify functionality in the browser
   - Check console for errors

### Adding New Features

#### Example: Adding a New Content Type

1. Add to the radio options:
```python
content_type = st.radio(
    "Choose Content Type",
    [
        "Interview Questions",
        "Model Answers",
        "Coding Problems",
        "Quiz (MCQs)",
        "Practice Tests"  # New option
    ]
)
```

2. Add case in `build_prompt()`:
```python
elif content_type == "Practice Tests":
    return f"""
Generate {difficulty} level practice test for "{domain}".
Include 10 questions with detailed solutions.
"""
```

---

## 🚢 Deployment

### Deploy to Streamlit Cloud

1. **Push to GitHub**:
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/interview-prep-assistant.git
git push -u origin main
```

2. **Deploy on Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub repository
   - Set secrets in the Streamlit Cloud dashboard
   - Click "Deploy"

3. **Add Secrets in Streamlit Cloud**:
   - Go to App Settings → Secrets
   - Add:
   ```toml
   GEMINI_API_KEY = "your-api-key"
   ```

---

## 📊 Performance Considerations

- **Response Time**: Typically 2-5 seconds for content generation
- **Rate Limits**: Gemini API has rate limits (check Google AI Studio)
- **Session State**: Persists during browser session
- **Memory**: Minimal - only stores current session data

---

## 🔒 Security Best Practices

1. **Never commit API keys** to version control
2. **Use `.gitignore`** for sensitive files
3. **Rotate API keys** periodically
4. **Use environment-specific** configurations
5. **Validate user inputs** before sending to API

### Recommended `.gitignore`:
```
# Virtual Environment
myenv/
venv/
env/

# Secrets
.streamlit/secrets.toml
.env

# Python
__pycache__/
*.py[cod]
*$py.class
*.so

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

---

## 📈 Future Enhancements

- [ ] User authentication
- [ ] Save/load previous sessions
- [ ] Export to PDF format
- [ ] Voice input support
- [ ] Progress tracking
- [ ] Performance analytics
- [ ] Multi-language support
- [ ] Custom prompt templates
- [ ] Database integration
- [ ] Collaborative features

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2026 Smart Interview Prep Assistant

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 👥 Authors

- **Ruchir** - Initial work and development

---

## 🙏 Acknowledgments

- **Google Gemini AI** - For providing the powerful AI API
- **Streamlit** - For the amazing web framework
- **Python Community** - For excellent libraries and support

---

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Email: support@example.com
- Documentation: [Link to docs]

---

## 📚 Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [Google Gemini AI Documentation](https://ai.google.dev/docs)
- [Python Official Documentation](https://docs.python.org/3/)
- [Virtual Environment Guide](https://docs.python.org/3/library/venv.html)

---

**Built with ❤️ using Streamlit + Google Gemini | Fully Dynamic Domain Support**

*Last Updated: January 21, 2026*
