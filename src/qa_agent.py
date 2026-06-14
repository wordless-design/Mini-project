"""
Q&A Agent Module

This module implements a conversational Q&A agent that answers user questions
strictly based on the video transcript content using Google Gemini AI.
"""

import google.generativeai as genai


def answer_question(transcript, question):
    """
    Answer a user question strictly based on the video transcript.
    
    The agent will:
    1. Search for relevant information in the transcript
    2. Provide accurate answers based on the transcript
    3. Clearly state if the answer is not available in the transcript
    
    Args:
        transcript (str): The video transcript
        question (str): The user's question
        
    Returns:
        str: The answer to the question
    """
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""You are a helpful study assistant. Answer the following question ONLY based on the provided video transcript.

IMPORTANT RULES:
1. Answer ONLY using information from the transcript
2. If the answer is not in the transcript, say: "This information is not available in the video transcript."
3. Be concise and clear
4. Provide context if needed
5. Do not make assumptions or use external knowledge

Video Transcript:
{transcript}

User Question: {question}

Answer:"""
    
    response = model.generate_content(prompt)
    return response.text


def ask_multiple_questions(transcript, questions):
    """
    Answer multiple questions about the transcript.
    
    Args:
        transcript (str): The video transcript
        questions (list): List of questions (strings)
        
    Returns:
        list: List of answers corresponding to each question
    """
    answers = []
    for question in questions:
        answer = answer_question(transcript, question)
        answers.append({
            'question': question,
            'answer': answer
        })
    return answers


def create_qa_session(transcript):
    """
    Create a Q&A session object for interactive questioning.
    
    This returns an object that can be used for multiple questions
    without reloading the transcript.
    
    Args:
        transcript (str): The video transcript
        
    Returns:
        QASession: A Q&A session object
    """
    return QASession(transcript)


class QASession:
    """
    A Q&A session for asking multiple questions about a transcript.
    """
    
    def __init__(self, transcript):
        """
        Initialize a Q&A session.
        
        Args:
            transcript (str): The video transcript
        """
        self.transcript = transcript
        self.conversation_history = []
    
    def ask(self, question):
        """
        Ask a question in the session.
        
        Args:
            question (str): The user's question
            
        Returns:
            dict: Contains the question and answer
        """
        answer = answer_question(self.transcript, question)
        
        # Store in conversation history
        self.conversation_history.append({
            'question': question,
            'answer': answer
        })
        
        return {
            'question': question,
            'answer': answer,
            'history_length': len(self.conversation_history)
        }
    
    def get_history(self):
        """
        Get the conversation history.
        
        Returns:
            list: List of question-answer pairs
        """
        return self.conversation_history
    
    def clear_history(self):
        """
        Clear the conversation history.
        """
        self.conversation_history = []
    
    def get_conversation_summary(self):
        """
        Get a formatted summary of the conversation.
        
        Returns:
            str: Formatted conversation summary
        """
        if not self.conversation_history:
            return "No questions asked yet."
        
        summary = "=== Q&A Session Summary ===\n\n"
        
        for i, item in enumerate(self.conversation_history, 1):
            summary += f"Q{i}. {item['question']}\n"
            summary += f"A: {item['answer']}\n\n"
        
        return summary
    
    def save_conversation(self, filename):
        """
        Save the conversation to a file.
        
        Args:
            filename (str): Output filename
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(self.get_conversation_summary())
            return True
        except Exception as e:
            print(f"Error saving conversation: {e}")
            return False


def validate_question(question):
    """
    Validate that a question is not empty and reasonable.
    
    Args:
        question (str): The question to validate
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not question or not isinstance(question, str):
        return False, "Question cannot be empty."
    
    if len(question.strip()) < 3:
        return False, "Question is too short. Please ask a more detailed question."
    
    if len(question) > 1000:
        return False, "Question is too long. Please keep it under 1000 characters."
    
    return True, None