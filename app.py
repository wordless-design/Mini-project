"""
YouTube Learning Agent - Streamlit Application

A complete AI-powered learning platform that processes YouTube videos and generates:
- Video Summaries
- Study Notes
- Multiple Choice Questions
- Interview Questions
- Interactive Q&A

Author: AI Learning Agent
Version: 1.0
"""

import streamlit as st
import os
from datetime import datetime
import google.generativeai as genai
from dotenv import load_dotenv

# Import project modules
from src.transcript import get_transcript_from_url
from src.summarizer import generate_all_summaries, initialize_gemini
from src.quiz_generator import generate_formatted_mcqs
from src.interview_generator import generate_formatted_interview_questions
from src.notes_generator import generate_all_notes
from src.qa_agent import create_qa_session, validate_question

# Load environment variables
load_dotenv()

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="YouTube Learning Agent",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        padding: 0.5rem;
        font-size: 1rem;
        font-weight: bold;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# INITIALIZATION & STATE MANAGEMENT
# ============================================================================

def initialize_session_state():
    """Initialize all session state variables."""
    if 'transcript' not in st.session_state:
        st.session_state.transcript = None
    if 'video_id' not in st.session_state:
        st.session_state.video_id = None
    if 'summaries' not in st.session_state:
        st.session_state.summaries = None
    if 'mcqs' not in st.session_state:
        st.session_state.mcqs = None
    if 'interview_questions' not in st.session_state:
        st.session_state.interview_questions = None
    if 'notes' not in st.session_state:
        st.session_state.notes = None
    if 'qa_session' not in st.session_state:
        st.session_state.qa_session = None
    if 'processing' not in st.session_state:
        st.session_state.processing = False

initialize_session_state()

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def get_api_key():
    """Get Gemini API key from environment or user input."""
    api_key = os.getenv('GEMINI_API_KEY')
    
    if not api_key:
        st.warning("⚠️ GEMINI_API_KEY not found in environment variables.")
        api_key = st.sidebar.text_input(
            "Enter your Google Gemini API Key:",
            type="password",
            help="Get your API key from https://makersuite.google.com/app/apikey"
        )
    
    return api_key


def create_output_directories():
    """Create output directories if they don't exist."""
    directories = [
        'outputs',
        'outputs/summaries',
        'outputs/quizzes',
        'outputs/notes',
        'outputs/interviews',
        'outputs/qa'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)


def get_timestamp_filename(prefix, extension='.txt'):
    """Generate a filename with timestamp."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{prefix}_{timestamp}{extension}"


def save_to_file(content, folder, prefix):
    """Save content to a file and return the filepath."""
    filename = get_timestamp_filename(prefix)
    filepath = os.path.join(folder, filename)
    
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return filepath
    except Exception as e:
        st.error(f"Error saving file: {e}")
        return None


# ============================================================================
# HEADER
# ============================================================================

st.title("🎥 YouTube Learning Agent")
st.markdown("""
**Transform any YouTube video into comprehensive learning materials**

This AI-powered platform automatically generates:
- 📝 Detailed Summaries & Key Takeaways
- 📚 Study Notes for Exams & Revision
- ❓ Multiple Choice Questions (MCQs)
- 💼 Interview Questions & Answers
- 💬 Interactive Q&A with the Content

---
""")

# ============================================================================
# SIDEBAR - CONFIGURATION
# ============================================================================

with st.sidebar:
    st.header("⚙️ Configuration")
    
    # API Key input
    api_key = get_api_key()
    
    if api_key:
        try:
            initialize_gemini(api_key)
            st.success("✅ Gemini API initialized successfully!")
        except Exception as e:
            st.error(f"❌ Error initializing Gemini API: {e}")
    else:
        st.error("❌ Gemini API key is required. Please provide one to continue.")
    
    # About section
    st.markdown("---")
    st.markdown("""
    ### About
    **Version:** 1.0  
    **Purpose:** Academic Mini Project  
    **Language:** Python 3.11+
    
    ### Features
    - 📥 YouTube video processing
    - 🤖 AI-powered content generation
    - 📁 Automatic file saving
    - 💬 Interactive Q&A
    
    ### Requirements
    - Google Gemini API Key
    - YouTube video with captions
    
    [Get Gemini API Key](https://makersuite.google.com/app/apikey)
    """)

# ============================================================================
# MAIN INTERFACE - STEP 1: URL INPUT
# ============================================================================

st.header("Step 1️⃣: Enter YouTube URL")

col1, col2 = st.columns([3, 1])

with col1:
    youtube_url = st.text_input(
        "Paste YouTube URL:",
        placeholder="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        help="Supports youtube.com and youtu.be URLs"
    )

with col2:
    process_button = st.button("🔄 Process Video", use_container_width=True)

# ============================================================================
# PROCESS VIDEO
# ============================================================================

if process_button and youtube_url and not st.session_state.processing:
    st.session_state.processing = True
    
    st.info("⏳ Processing video... This may take a minute.")
    
    # Step 1: Extract Transcript
    with st.spinner("📥 Extracting transcript..."):
        transcript_result = get_transcript_from_url(youtube_url)
        
        if transcript_result['success']:
            st.session_state.transcript = transcript_result['transcript']
            st.session_state.video_id = transcript_result.get('video_id')
            st.success("✅ Transcript extracted successfully!")
        else:
            st.error(transcript_result['error'])
            st.session_state.processing = False
            st.stop()
    
    # Step 2: Generate Content
    if st.session_state.transcript and api_key:
        
        # Generate Summaries
        with st.spinner("📝 Generating summaries..."):
            summaries = generate_all_summaries(st.session_state.transcript)
            if summaries['success']:
                st.session_state.summaries = summaries
                st.success("✅ Summaries generated!")
            else:
                st.warning(f"⚠️ {summaries['error']}")
        
        # Generate MCQs
        with st.spinner("❓ Generating MCQs..."):
            mcqs = generate_formatted_mcqs(st.session_state.transcript)
            if mcqs['success']:
                st.session_state.mcqs = mcqs
                st.success("✅ MCQs generated!")
            else:
                st.warning(f"⚠️ {mcqs['error']}")
        
        # Generate Interview Questions
        with st.spinner("💼 Generating interview questions..."):
            interview = generate_formatted_interview_questions(st.session_state.transcript)
            if interview['success']:
                st.session_state.interview_questions = interview
                st.success("✅ Interview questions generated!")
            else:
                st.warning(f"⚠️ {interview['error']}")
        
        # Generate Notes
        with st.spinner("📚 Generating study notes..."):
            notes = generate_all_notes(st.session_state.transcript)
            if notes['success']:
                st.session_state.notes = notes
                st.success("✅ Study notes generated!")
            else:
                st.warning(f"⚠️ {notes['error']}")
        
        # Create Q&A Session
        st.session_state.qa_session = create_qa_session(st.session_state.transcript)
        
        st.session_state.processing = False

# ============================================================================
# DISPLAY RESULTS - ONLY IF CONTENT IS GENERATED
# ============================================================================

if st.session_state.transcript:
    
    st.markdown("---")
    st.success(f"✅ Content loaded for video ID: {st.session_state.video_id}")
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📝 Summaries",
        "📚 Study Notes",
        "❓ MCQs",
        "💼 Interviews",
        "💬 Q&A"
    ])
    
    create_output_directories()
    
    # ========================================================================
    # TAB 1: SUMMARIES
    # ========================================================================
    
    with tab1:
        st.header("📝 Video Summaries")
        
        if st.session_state.summaries and st.session_state.summaries['success']:
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Short Summary")
                st.write(st.session_state.summaries['short_summary'])
                if st.button("💾 Save Short Summary", key="save_short_summary"):
                    filepath = save_to_file(
                        st.session_state.summaries['short_summary'],
                        'outputs/summaries',
                        'short_summary'
                    )
                    if filepath:
                        st.success(f"✅ Saved to: {filepath}")
            
            with col2:
                st.subheader("Key Takeaways")
                st.write(st.session_state.summaries['key_takeaways'])
                if st.button("💾 Save Takeaways", key="save_takeaways"):
                    filepath = save_to_file(
                        st.session_state.summaries['key_takeaways'],
                        'outputs/summaries',
                        'key_takeaways'
                    )
                    if filepath:
                        st.success(f"✅ Saved to: {filepath}")
            
            st.subheader("Detailed Summary")
            st.write(st.session_state.summaries['detailed_summary'])
            
            if st.button("💾 Save Detailed Summary", key="save_detailed_summary"):
                filepath = save_to_file(
                    st.session_state.summaries['detailed_summary'],
                    'outputs/summaries',
                    'detailed_summary'
                )
                if filepath:
                    st.success(f"✅ Saved to: {filepath}")
        
        else:
            st.info("📥 Process a video to generate summaries.")
    
    # ========================================================================
    # TAB 2: STUDY NOTES
    # ========================================================================
    
    with tab2:
        st.header("📚 Study Notes")
        
        if st.session_state.notes and st.session_state.notes['success']:
            
            # Create sub-tabs for different note types
            notes_tab1, notes_tab2, notes_tab3, notes_tab4 = st.tabs([
                "📖 Exam Notes",
                "🎯 Bullet Points",
                "💡 Concepts",
                "⚡ Revision"
            ])
            
            with notes_tab1:
                st.subheader("Exam Study Notes")
                st.write(st.session_state.notes['exam_notes'])
                if st.button("💾 Save Exam Notes", key="save_exam_notes"):
                    filepath = save_to_file(
                        st.session_state.notes['exam_notes'],
                        'outputs/notes',
                        'exam_notes'
                    )
                    if filepath:
                        st.success(f"✅ Saved to: {filepath}")
            
            with notes_tab2:
                st.subheader("Bullet Point Notes")
                st.write(st.session_state.notes['bullet_notes'])
                if st.button("💾 Save Bullet Notes", key="save_bullet_notes"):
                    filepath = save_to_file(
                        st.session_state.notes['bullet_notes'],
                        'outputs/notes',
                        'bullet_notes'
                    )
                    if filepath:
                        st.success(f"✅ Saved to: {filepath}")
            
            with notes_tab3:
                st.subheader("Important Concepts")
                st.write(st.session_state.notes['concepts'])
                if st.button("💾 Save Concepts", key="save_concepts"):
                    filepath = save_to_file(
                        st.session_state.notes['concepts'],
                        'outputs/notes',
                        'concepts'
                    )
                    if filepath:
                        st.success(f"✅ Saved to: {filepath}")
            
            with notes_tab4:
                st.subheader("Quick Revision Notes")
                st.write(st.session_state.notes['revision_notes'])
                if st.button("💾 Save Revision Notes", key="save_revision"):
                    filepath = save_to_file(
                        st.session_state.notes['revision_notes'],
                        'outputs/notes',
                        'revision_notes'
                    )
                    if filepath:
                        st.success(f"✅ Saved to: {filepath}")
        
        else:
            st.info("📥 Process a video to generate study notes.")
    
    # ========================================================================
    # TAB 3: MULTIPLE CHOICE QUESTIONS
    # ========================================================================
    
    with tab3:
        st.header("❓ Multiple Choice Questions")
        
        if st.session_state.mcqs and st.session_state.mcqs['success']:
            st.write(st.session_state.mcqs['mcqs'])
            
            if st.button("💾 Save MCQs", key="save_mcqs"):
                filepath = save_to_file(
                    st.session_state.mcqs['mcqs'],
                    'outputs/quizzes',
                    'mcqs'
                )
                if filepath:
                    st.success(f"✅ Saved to: {filepath}")
        
        else:
            st.info("📥 Process a video to generate MCQs.")
    
    # ========================================================================
    # TAB 4: INTERVIEW QUESTIONS
    # ========================================================================
    
    with tab4:
        st.header("💼 Interview Questions & Answers")
        
        if st.session_state.interview_questions and st.session_state.interview_questions['success']:
            st.write(st.session_state.interview_questions['questions'])
            
            if st.button("💾 Save Interview Questions", key="save_interview"):
                filepath = save_to_file(
                    st.session_state.interview_questions['questions'],
                    'outputs/interviews',
                    'interview_questions'
                )
                if filepath:
                    st.success(f"✅ Saved to: {filepath}")
        
        else:
            st.info("📥 Process a video to generate interview questions.")
    
    # ========================================================================
    # TAB 5: INTERACTIVE Q&A
    # ========================================================================
    
    with tab5:
        st.header("💬 Interactive Q&A")
        st.markdown("""
        Ask any question about the video content.  
        The agent will answer strictly based on the video transcript.
        """)
        
        if st.session_state.qa_session:
            # Display conversation history
            if st.session_state.qa_session.conversation_history:
                st.subheader("Conversation History")
                for i, item in enumerate(st.session_state.qa_session.conversation_history, 1):
                    st.markdown(f"**Q{i}:** {item['question']}")
                    st.markdown(f"**A:** {item['answer']}")
                    st.markdown("---")
            
            # Question input
            st.subheader("Ask a Question")
            
            user_question = st.text_area(
                "Enter your question about the video:",
                placeholder="What is the main topic discussed in this video?",
                height=100
            )
            
            if st.button("🔍 Get Answer", key="submit_question"):
                # Validate question
                is_valid, error_msg = validate_question(user_question)
                
                if not is_valid:
                    st.error(f"❌ {error_msg}")
                else:
                    with st.spinner("🤔 Thinking..."):
                        result = st.session_state.qa_session.ask(user_question)
                        st.success("✅ Question answered!")
                        st.markdown(f"**Answer:**\n\n{result['answer']}")
            
            # Save conversation
            if st.session_state.qa_session.conversation_history:
                if st.button("💾 Save Conversation", key="save_conversation"):
                    filepath = save_to_file(
                        st.session_state.qa_session.get_conversation_summary(),
                        'outputs/qa',
                        'qa_conversation'
                    )
                    if filepath:
                        st.success(f"✅ Saved to: {filepath}")
        
        else:
            st.info("📥 Process a video to enable Q&A.")
    
    # ========================================================================
    # FOOTER WITH OPTIONS
    # ========================================================================
    
    st.markdown("---")
    
    footer_col1, footer_col2, footer_col3 = st.columns(3)
    
    with footer_col1:
        if st.button("🗑️ Clear Session", key="clear_session"):
            for key in st.session_state.keys():
                del st.session_state[key]
            st.rerun()
    
    with footer_col2:
        st.markdown("**📁 Output Directory:** `./outputs/`")
    
    with footer_col3:
        if st.button("📂 Open Outputs Folder", key="open_outputs"):
            st.info("📁 Check the `outputs/` folder in your project directory.")

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("""
---
<div align="center">
    <strong>YouTube Learning Agent v1.0</strong><br>
    Built with Python, Streamlit & Google Gemini AI<br>
    <em>Academic Mini Project for College</em>
</div>
""", unsafe_allow_html=True)