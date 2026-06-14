"""
YouTube Learning Agent - Source Package

This package contains all the modules for the YouTube Learning Agent application.

Modules:
- transcript: Extract transcripts from YouTube videos
- summarizer: Generate summaries from transcripts
- quiz_generator: Generate MCQs
- interview_generator: Generate interview questions
- notes_generator: Generate study notes
- qa_agent: Interactive Q&A agent
"""

__version__ = "1.0"
__author__ = "AI Learning Agent"
__description__ = "YouTube Learning Agent - AI-powered learning platform"

# Import main functions for easier access
try:
    from .transcript import get_transcript_from_url
    from .summarizer import generate_all_summaries
    from .quiz_generator import generate_formatted_mcqs
    from .interview_generator import generate_formatted_interview_questions
    from .notes_generator import generate_all_notes
    from .qa_agent import create_qa_session, answer_question
except ImportError as e:
    print(f"Warning: Could not import all modules: {e}")