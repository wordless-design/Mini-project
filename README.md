# 🎥 YouTube Learning Agent

A complete AI-powered learning platform that automatically processes YouTube videos and generates comprehensive study materials.

**Status:** ✅ Complete & Production-Ready  
**Version:** 1.0  
**Purpose:** Academic Mini Project  

---

## 📋 Table of Contents

- [Features](#-features)
- [Project Overview](#-project-overview)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Setup & Configuration](#-setup--configuration)
- [Running the Application](#-running-the-application)
- [How to Use](#-how-to-use)
- [API Key Setup](#-api-key-setup)
- [Troubleshooting](#-troubleshooting)
- [Future Enhancements](#-future-enhancements)

---

## ✨ Features

### 🎯 Core Capabilities

1. **📥 YouTube Transcript Extraction**
   - Extracts captions from any YouTube video
   - Handles multiple URL formats
   - Robust error handling for unavailable transcripts

2. **📝 Intelligent Summarization**
   - Short Summary (2-3 paragraphs)
   - Detailed Summary with multiple sections
   - Key Takeaways (top 10 points)

3. **📚 Study Notes Generation**
   - Exam Study Notes with key definitions
   - Bullet Point Notes for quick reference
   - Important Concepts with explanations
   - Quick Revision Notes for last-minute prep

4. **❓ Multiple Choice Questions (MCQs)**
   - Generates 10 MCQs with 4 options each
   - Includes correct answers
   - Tests comprehensive understanding

5. **💼 Interview Questions**
   - 10 Open-ended interview questions
   - Detailed answers based on video content
   - Tests practical understanding

6. **💬 Interactive Q&A**
   - Ask custom questions about the video
   - AI answers strictly from transcript
   - Maintains conversation history
   - Save Q&A sessions

7. **💾 Automatic File Saving**
   - Saves all generated content as text files
   - Organized folder structure
   - Timestamp-based filenames for version control

---

## 🎯 Project Overview

### Goal

Build an AI Agent that accepts a YouTube video URL and automatically:
- Extracts and processes the video transcript
- Generates summaries, notes, quizzes, and interview questions
- Allows custom Q&A with the video content
- Saves all output in organized text files

### Use Cases

- 👨‍🎓 **Students:** Generate study materials from educational videos
- 👨‍🏫 **Teachers:** Create assessment materials from video content
- 📚 **Learners:** Get quick summaries and revision notes
- 💼 **Professionals:** Extract key takeaways from professional videos

---

## 🛠️ Tech Stack

- **Language:** Python 3.11+
- **AI Model:** Google Gemini API (gemini-pro)
- **Transcript API:** YouTube Transcript API
- **Frontend:** Streamlit
- **Configuration:** python-dotenv
- **HTTP:** Requests library

### Dependencies

```
google-generativeai==0.3.0
youtube-transcript-api==0.6.1
python-dotenv==1.0.0
streamlit==1.28.1
requests==2.31.0
```

---

## 📁 Project Structure

```
Mini-project/

├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── README.md                       # This file

├── src/                            # Source modules
│   ├── __init__.py                 # Package initializer
│   ├── transcript.py               # Transcript extraction
│   ├── summarizer.py               # Summary generation
│   ├── quiz_generator.py           # MCQ generation
│   ├── interview_generator.py      # Interview Q&A generation
│   ├── notes_generator.py          # Study notes generation
│   └── qa_agent.py                 # Interactive Q&A agent

└── outputs/                        # Generated content (auto-created)
    ├── summaries/                  # Summary files
    ├── quizzes/                    # MCQ files
    ├── notes/                      # Study notes files
    ├── interviews/                 # Interview questions files
    └── qa/                         # Q&A conversation files
```

---

## 💻 Installation

### Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Git (for version control)
- Google Gemini API Key

### Step 1: Clone the Repository

```bash
git clone https://github.com/wordless-design/Mini-project.git
cd Mini-project
```

### Step 2: Create Virtual Environment (Optional but Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙️ Setup & Configuration

### Step 1: Get Google Gemini API Key

1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key

### Step 2: Configure Environment Variables

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` file and add your API key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

   **Example:**
   ```
   GEMINI_API_KEY=AIzaSyB_1234567890abcdefghijklmnop
   ```

**⚠️ Security Note:** Never commit `.env` file to version control. It's already in `.gitignore`.

---

## 🚀 Running the Application

### Method 1: Run with Streamlit (Recommended)

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Method 2: Run with Python

```bash
python app.py
```

---

## 📖 How to Use

### Step 1: Launch the Application

```bash
streamlit run app.py
```

### Step 2: Paste YouTube URL

1. Paste a YouTube video URL in the input field
2. Supported formats:
   - `https://www.youtube.com/watch?v=VIDEO_ID`
   - `https://youtu.be/VIDEO_ID`

### Step 3: Process Video

Click the **"🔄 Process Video"** button to:
- Extract transcript
- Generate summaries
- Generate MCQs
- Generate interview questions
- Generate study notes
- Initialize Q&A session

### Step 4: Explore Generated Content

Use the tabs to view:
- **📝 Summaries** - Video summaries and key takeaways
- **📚 Study Notes** - Different types of study notes
- **❓ MCQs** - 10 multiple choice questions
- **💼 Interviews** - 10 interview questions
- **💬 Q&A** - Ask custom questions

### Step 5: Save Content

- Click **"💾 Save"** buttons to save any content
- All files are automatically saved to the `outputs/` folder
- Each file gets a timestamp for version control

### Step 6: Interactive Q&A

1. Go to the **💬 Q&A** tab
2. Type your question about the video
3. Click **"🔍 Get Answer"**
4. The AI will answer strictly based on the transcript
5. Save the conversation for later

---

## 🔑 API Key Setup (Detailed)

### Getting Gemini API Key

1. **Go to Google AI Studio:**
   - Visit: https://makersuite.google.com/app/apikey

2. **Sign In:**
   - Use your Google account
   - If you don't have one, create it

3. **Create API Key:**
   - Click "Create API Key"
   - Click "Create API key in new project"
   - Copy the generated key

4. **Add to Your Project:**
   - Create/Edit `.env` file in project root
   - Add: `GEMINI_API_KEY=your_copied_key`

### Alternative: Use API Key Directly in Streamlit

If you don't have a `.env` file:
1. Run: `streamlit run app.py`
2. The app will prompt for API key in the sidebar
3. Paste your API key in the text input

---

## ❌ Troubleshooting

### Issue: "GEMINI_API_KEY not found"

**Solution:**
- Create `.env` file in project root
- Add `GEMINI_API_KEY=your_api_key`
- Restart the application

### Issue: "Transcripts are disabled for this video"

**Reason:** The video owner has disabled captions

**Solution:**
- Try another video with captions enabled
- Check if the video has "Subtitles/CC" available

### Issue: "No transcript found"

**Reason:** Video doesn't have English captions

**Solution:**
- Use a video with English captions
- Some videos only have auto-generated captions

### Issue: "Error initializing Gemini API"

**Reason:** Invalid or expired API key

**Solution:**
- Verify your API key at: https://makersuite.google.com/app/apikey
- Get a new API key if yours is expired
- Ensure there are no extra spaces or characters

### Issue: Streamlit app won't start

**Solution:**
```bash
# Reinstall streamlit
pip install --upgrade streamlit

# Or use specific version
pip install streamlit==1.28.1
```

---

## 🎓 Academic Use Cases

1. **Study Material Generation:**
   - Convert lecture videos to study notes
   - Generate practice questions automatically
   - Create revision materials

2. **Assessment Creation:**
   - Generate MCQs for quizzes
   - Create interview questions for assessments
   - Test student understanding

3. **Learning Enhancement:**
   - Quick summaries for time-pressed students
   - Interactive Q&A for deeper learning
   - Multiple content formats for different learning styles

4. **Research:**
   - Extract key concepts from educational content
   - Organize information systematically
   - Generate comprehensive notes

---

## 🚀 Future Enhancements

### Planned Features

1. **Multi-language Support**
   - Support for non-English transcripts
   - Auto-detection of video language
   - Generate content in multiple languages

2. **Advanced Content Generation**
   - Flashcards generation
   - Mind maps and diagrams
   - Video timeline with key moments
   - Custom difficulty levels for MCQs

3. **Collaborative Features**
   - Share generated content with classmates
   - Collaborative Q&A sessions
   - Comment and annotation system

4. **Analytics & Insights**
   - Track learning progress
   - Identify weak areas from Q&A sessions
   - Generate personalized study recommendations

5. **Database Integration**
   - Store processed videos and content
   - Search through past materials
   - Version history of generated content

6. **Export Formats**
   - PDF export with formatting
   - Word document export
   - Markdown export
   - JSON export for integration

---

## 📞 Support & Contribution

### Issues & Bugs
If you encounter any issues:
1. Check [Troubleshooting](#-troubleshooting) section
2. Review error messages carefully
3. Ensure all dependencies are installed

### Suggestions
For feature suggestions or improvements:
- Create an issue in the repository
- Provide detailed description
- Include example use cases

---

## 📜 License

This project is open source and available for educational purposes.

---

## 👨‍💼 Author

**YouTube Learning Agent v1.0**
- Created as an Academic Mini Project
- Built with Python, Streamlit & Google Gemini AI
- Perfect for students and educators

---

## 🙏 Acknowledgments

- Google Gemini AI for powerful language models
- YouTube Transcript API for transcript extraction
- Streamlit for easy UI development

---

## 📚 Learning Resources

- [Google Gemini Documentation](https://ai.google.dev/)
- [YouTube Transcript API Docs](https://github.com/jdepoix/youtube-transcript-api)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Python Documentation](https://docs.python.org/3/)

---

**Last Updated:** January 2024  
**Version:** 1.0  
**Status:** ✅ Production Ready

```
Happy Learning! 🚀📚
```