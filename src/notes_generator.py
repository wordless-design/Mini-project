"""
Notes Generator Module

This module generates study notes from video transcripts
using Google Gemini AI API.
"""

import google.generativeai as genai


def generate_exam_notes(transcript):
    """
    Generate exam-focused notes from the transcript.
    
    These notes highlight important definitions, concepts, and facts
    that are typically tested in exams.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        str: Exam notes
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""Based on the following video transcript, generate EXAM STUDY NOTES.

Include:
1. Key Definitions: Important terms and their definitions
2. Important Facts: Critical facts that must be remembered
3. Concepts Explained: Main concepts with brief explanations
4. Formulas/Processes: If any technical processes or formulas are mentioned
5. Common Pitfalls: Things students commonly get wrong

Format clearly with section headings and bullet points.

Transcript:
{transcript}"""
    
    response = model.generate_content(prompt)
    return response.text


def generate_bullet_point_notes(transcript):
    """
    Generate quick bullet-point notes from the transcript.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        str: Bullet point notes
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""Based on the following video transcript, create CONCISE BULLET POINT NOTES.

Format:
- Start with main topic
- Use bullet points for sub-topics
- Keep each bullet to 1-2 lines maximum
- Use hierarchical structure (main bullets with sub-bullets)
- Make it quick to scan and remember

Transcript:
{transcript}"""
    
    response = model.generate_content(prompt)
    return response.text


def generate_important_concepts(transcript):
    """
    Extract and explain the most important concepts from the transcript.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        str: Important concepts with explanations
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""From the following video transcript, identify and explain the TOP 10 MOST IMPORTANT CONCEPTS.

For each concept:
1. Name of the concept
2. Brief definition (1-2 sentences)
3. Why it's important (1 sentence)
4. How it relates to the overall topic (1 sentence)

Format as a numbered list.

Transcript:
{transcript}"""
    
    response = model.generate_content(prompt)
    return response.text


def generate_revision_notes(transcript):
    """
    Generate revision-focused notes - condensed version for quick review.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        str: Quick revision notes
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""Based on the following video transcript, create QUICK REVISION NOTES.

This should be the most condensed version possible that:
- Covers all main points
- Can be read in 5-10 minutes
- Uses short phrases, not sentences
- Uses symbols and abbreviations where possible (e.g., →, ∝, etc.)
- Organized hierarchically

Transcript:
{transcript}"""
    
    response = model.generate_content(prompt)
    return response.text


def generate_all_notes(transcript):
    """
    Generate all types of notes from the transcript.
    
    This is the main entry point for notes generation.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        dict: Contains all note types
    """
    try:
        exam_notes = generate_exam_notes(transcript)
        bullet_notes = generate_bullet_point_notes(transcript)
        concepts = generate_important_concepts(transcript)
        revision_notes = generate_revision_notes(transcript)
        
        return {
            'success': True,
            'exam_notes': exam_notes,
            'bullet_notes': bullet_notes,
            'concepts': concepts,
            'revision_notes': revision_notes,
            'error': None
        }
    except Exception as e:
        return {
            'success': False,
            'exam_notes': None,
            'bullet_notes': None,
            'concepts': None,
            'revision_notes': None,
            'error': f"❌ Error generating notes: {str(e)}"
        }


def save_notes_to_file(notes_text, filename):
    """
    Save notes to a text file.
    
    Args:
        notes_text (str): The notes text
        filename (str): Output filename
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(notes_text)
        return True
    except Exception as e:
        print(f"Error saving notes: {e}")
        return False