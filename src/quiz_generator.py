"""
Quiz Generator Module

This module generates Multiple Choice Questions (MCQs) from video transcripts
using Google Gemini AI API.
"""

import google.generativeai as genai
import re


def generate_mcqs(transcript):
    """
    Generate 10 Multiple Choice Questions with 4 options each from the transcript.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        str: Formatted MCQs with options and answers
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""Based on the following video transcript, generate exactly 10 MULTIPLE CHOICE QUESTIONS.

For each question:
- Provide 4 options (A, B, C, D)
- Mark the CORRECT answer clearly
- Make questions test understanding of key concepts

Format each question like this:

Q1. [Question text]
A. [Option A]
B. [Option B]
C. [Option C]
D. [Option D]
Answer: [A/B/C/D]

Do this for all 10 questions. No additional text.

Transcript:
{transcript}"""
    
    response = model.generate_content(prompt)
    return response.text


def parse_mcq_response(mcq_text):
    """
    Parse the MCQ response to extract questions and answers.
    
    Args:
        mcq_text (str): Raw MCQ text from Gemini
        
    Returns:
        list: List of dictionaries containing questions and answers
    """
    questions = []
    
    # Split by Q number pattern
    q_blocks = re.split(r'Q\d+\.\s+', mcq_text)
    
    for block in q_blocks:
        if not block.strip():
            continue
        
        lines = block.strip().split('\n')
        if len(lines) < 5:
            continue
        
        question = {
            'text': lines[0],
            'options': {},
            'answer': None
        }
        
        for line in lines[1:]:
            if line.startswith('A.'):
                question['options']['A'] = line[2:].strip()
            elif line.startswith('B.'):
                question['options']['B'] = line[2:].strip()
            elif line.startswith('C.'):
                question['options']['C'] = line[2:].strip()
            elif line.startswith('D.'):
                question['options']['D'] = line[2:].strip()
            elif 'Answer:' in line:
                question['answer'] = line.split('Answer:')[1].strip()[0]
        
        if question['options']:
            questions.append(question)
    
    return questions


def generate_formatted_mcqs(transcript):
    """
    Generate MCQs and return in a formatted, structured way.
    
    This is the main entry point for MCQ generation.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        dict: Contains formatted MCQs
    """
    try:
        mcq_text = generate_mcqs(transcript)
        questions = parse_mcq_response(mcq_text)
        
        # If parsing failed, return raw text
        if not questions:
            return {
                'success': True,
                'mcqs': mcq_text,
                'parsed': False,
                'error': None
            }
        
        return {
            'success': True,
            'mcqs': mcq_text,
            'parsed_questions': questions,
            'parsed': True,
            'error': None
        }
    except Exception as e:
        return {
            'success': False,
            'mcqs': None,
            'parsed_questions': None,
            'parsed': False,
            'error': f"❌ Error generating MCQs: {str(e)}"
        }


def save_mcqs_to_file(mcq_text, filename):
    """
    Save MCQs to a text file.
    
    Args:
        mcq_text (str): The MCQ text
        filename (str): Output filename
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(mcq_text)
        return True
    except Exception as e:
        print(f"Error saving MCQs: {e}")
        return False