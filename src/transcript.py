"""
Transcript Extraction Module

This module handles extracting transcripts from YouTube videos.
It extracts the video ID from the URL and fetches the transcript using the YouTube Transcript API.
"""

import re
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound


def extract_video_id(youtube_url):
    """
    Extract video ID from various YouTube URL formats.
    
    Supports:
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    - https://www.youtube.com/watch?v=VIDEO_ID&t=...
    
    Args:
        youtube_url (str): The YouTube URL
        
    Returns:
        str: The video ID if found, None otherwise
    """
    # Pattern for standard YouTube URL
    pattern1 = r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([0-9A-Za-z_-]{11})'
    
    match = re.search(pattern1, youtube_url)
    if match:
        return match.group(1)
    
    return None


def fetch_transcript(video_id):
    """
    Fetch transcript from YouTube video using video ID.
    
    Args:
        video_id (str): The YouTube video ID
        
    Returns:
        str: The complete transcript as a single string
        
    Raises:
        TranscriptsDisabled: If transcripts are disabled for the video
        NoTranscriptFound: If no transcript is available
        Exception: For other API errors
    """
    try:
        # Fetch transcript
        transcript_data = YouTubeTranscriptApi.get_transcript(video_id)
        
        # Combine all text snippets into one continuous transcript
        transcript = ' '.join([item['text'] for item in transcript_data])
        
        return transcript
        
    except TranscriptsDisabled:
        raise Exception(f"❌ Transcripts are disabled for this video (ID: {video_id})")
    except NoTranscriptFound:
        raise Exception(f"❌ No transcript found for this video (ID: {video_id})")
    except Exception as e:
        raise Exception(f"❌ Error fetching transcript: {str(e)}")


def get_transcript_from_url(youtube_url):
    """
    Complete function to extract transcript from a YouTube URL.
    
    This is the main entry point for transcript extraction.
    
    Args:
        youtube_url (str): The YouTube URL
        
    Returns:
        dict: Contains 'success' (bool), 'transcript' (str), and 'error' (str if failed)
    """
    # Validate URL
    if not youtube_url or not isinstance(youtube_url, str):
        return {
            'success': False,
            'transcript': None,
            'error': '❌ Please provide a valid YouTube URL'
        }
    
    # Extract video ID
    video_id = extract_video_id(youtube_url)
    if not video_id:
        return {
            'success': False,
            'transcript': None,
            'error': '❌ Invalid YouTube URL format. Please use a valid YouTube link.'
        }
    
    try:
        # Fetch transcript
        transcript = fetch_transcript(video_id)
        
        if not transcript or len(transcript.strip()) == 0:
            return {
                'success': False,
                'transcript': None,
                'error': '❌ Transcript is empty. Please try another video.'
            }
        
        return {
            'success': True,
            'transcript': transcript,
            'video_id': video_id,
            'error': None
        }
        
    except Exception as e:
        return {
            'success': False,
            'transcript': None,
            'error': str(e)
        }