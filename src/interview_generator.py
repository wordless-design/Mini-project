"""
Interview Question Generator Module

This module generates Interview Questions with detailed answers from video transcripts
using Google Gemini AI API.
"""

import google.generativeai as genai
import re


def generate_interview_questions(transcript):
    """
    Generate 10 Interview Questions with detailed answers from the transcript.
    
    These are typically more open-ended and test deeper understanding.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        str: Formatted interview questions with detailed answers
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""Based on the following video transcript, generate exactly 10 INTERVIEW QUESTIONS.

These should be:
- Open-ended questions (not simple yes/no)
- Test practical understanding
- Suitable for technical/professional interviews
- Include detailed, comprehensive answers

Format each question like this:

Q1. [Interview question]
Answer: [Detailed answer from the transcript - 3-5 sentences]

Do this for all 10 questions. Ensure answers are specific to the video content.

Transcript:
{transcript}"""
    
    response = model.generate_content(prompt)
    return response.text


def parse_interview_response(interview_text):
    """
    Parse the interview questions response to extract Q&A pairs.
    
    Args:
        interview_text (str): Raw interview text from Gemini
        
    Returns:
        list: List of dictionaries containing questions and answers
    """
    qa_pairs = []
    
    # Split by Q number pattern
    q_blocks = re.split(r'Q\d+\.\s+', interview_text)
    
    for block in q_blocks:
        if not block.strip():
            continue
        
        # Split question and answer
        if 'Answer:' in block:
            parts = block.split('Answer:', 1)
            question = parts[0].strip()
            answer = parts[1].strip() if len(parts) > 1 else ""
            
            if question:
                qa_pairs.append({
                    'question': question,
                    'answer': answer
                })
    
    return qa_pairs


def generate_formatted_interview_questions(transcript):
    """
    Generate interview questions and return in a formatted, structured way.
    
    This is the main entry point for interview question generation.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        dict: Contains formatted interview questions
    """
    try:
        interview_text = generate_interview_questions(transcript)
        qa_pairs = parse_interview_response(interview_text)
        
        # If parsing failed, return raw text
        if not qa_pairs:
            return {
                'success': True,
                'questions': interview_text,
                'parsed': False,
                'error': None
            }
        
        return {
            'success': True,
            'questions': interview_text,
            'parsed_qa': qa_pairs,
            'parsed': True,
            'error': None
        }
    except Exception as e:
        return {
            'success': False,
            'questions': None,
            'parsed_qa': None,
            'parsed': False,
            'error': f"❌ Error generating interview questions: {str(e)}"
        }


def save_interview_questions_to_file(questions_text, filename):
    """
    Save interview questions to a text file.
    
    Args:
        questions_text (str): The interview questions text
        filename (str): Output filename
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(questions_text)
        return True
    except Exception as e:
        print(f"Error saving interview questions: {e}")
        return False