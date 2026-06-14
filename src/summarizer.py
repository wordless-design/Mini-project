"""
Summarizer Module

This module generates different types of summaries from video transcripts
using Google Gemini AI API.
"""

import google.generativeai as genai


def initialize_gemini(api_key):
    """
    Initialize the Gemini API with the provided API key.
    
    Args:
        api_key (str): Google Gemini API key
    """
    genai.configure(api_key=api_key)


def generate_short_summary(transcript):
    """
    Generate a short summary (2-3 paragraphs) of the transcript.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        str: The short summary
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""Based on the following video transcript, provide a SHORT and CONCISE summary in 2-3 paragraphs.
    
Transcript:
{transcript}

Provide only the summary, no additional text."""
    
    response = model.generate_content(prompt)
    return response.text


def generate_detailed_summary(transcript):
    """
    Generate a detailed summary with multiple sections.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        str: The detailed summary
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""Based on the following video transcript, provide a DETAILED summary with these sections:

1. Overview: What is the video about? (1-2 paragraphs)
2. Main Points: List the 5-7 most important points discussed (as bullet points)
3. Key Takeaways: What should viewers remember? (3-4 bullet points)
4. Context: Who should watch this and why? (1 paragraph)

Transcript:
{transcript}

Format your response with clear section headings."""
    
    response = model.generate_content(prompt)
    return response.text


def generate_key_takeaways(transcript):
    """
    Generate key takeaways from the transcript.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        str: Key takeaways as bullet points
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""From the following video transcript, extract and list the TOP 10 KEY TAKEAWAYS.
    
Format them as numbered bullet points. Be concise and clear.

Transcript:
{transcript}

Provide only the numbered list, no additional text."""
    
    response = model.generate_content(prompt)
    return response.text


def generate_all_summaries(transcript):
    """
    Generate all types of summaries from the transcript.
    
    This is the main entry point for summary generation.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        dict: Contains all summary types
    """
    try:
        short_summary = generate_short_summary(transcript)
        detailed_summary = generate_detailed_summary(transcript)
        key_takeaways = generate_key_takeaways(transcript)
        
        return {
            'success': True,
            'short_summary': short_summary,
            'detailed_summary': detailed_summary,
            'key_takeaways': key_takeaways,
            'error': None
        }
    except Exception as e:
        return {
            'success': False,
            'short_summary': None,
            'detailed_summary': None,
            'key_takeaways': None,
            'error': f"❌ Error generating summaries: {str(e)}"
        }