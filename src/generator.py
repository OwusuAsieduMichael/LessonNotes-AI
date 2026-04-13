"""
LLM Integration Module
Handles communication with OpenAI API for lesson note generation.
"""

from openai import OpenAI
from typing import Optional
import os
from dotenv import load_dotenv

from .prompt import SYSTEM_PROMPT, create_user_prompt, create_difficulty_aware_prompt

load_dotenv()


class LessonGenerator:
    """Handles AI-powered lesson note generation."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the lesson generator.
        
        Args:
            api_key: OpenAI API key (defaults to environment variable)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not found. Set OPENAI_API_KEY environment variable.")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = os.getenv("MODEL_NAME", "gpt-4o-mini")
        self.temperature = float(os.getenv("TEMPERATURE", "0.7"))
        self.max_tokens = int(os.getenv("MAX_TOKENS", "2500"))
    
    def generate_lesson(
        self,
        topic: str,
        subject: str,
        level: str,
        duration: str = "40 minutes",
        difficulty: Optional[str] = None
    ) -> str:
        """
        Generate a structured lesson note.
        
        Args:
            topic: The lesson topic
            subject: The subject area
            level: The class level
            duration: Lesson duration
            difficulty: Optional difficulty level (beginner/intermediate/advanced)
        
        Returns:
            Generated lesson note as a string
        """
        # Create appropriate prompt
        if difficulty:
            user_prompt = create_difficulty_aware_prompt(
                topic, subject, level, duration, difficulty
            )
        else:
            user_prompt = create_user_prompt(topic, subject, level, duration)
        
        try:
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            
            lesson_note = response.choices[0].message.content
            return lesson_note
        
        except Exception as e:
            raise Exception(f"Error generating lesson: {str(e)}")
    
    def generate_with_context(
        self,
        topic: str,
        subject: str,
        level: str,
        curriculum_context: str,
        duration: str = "40 minutes"
    ) -> str:
        """
        Generate a lesson note with additional curriculum context (RAG approach).
        
        Args:
            topic: The lesson topic
            subject: The subject area
            level: The class level
            curriculum_context: Additional curriculum information
            duration: Lesson duration
        
        Returns:
            Generated lesson note as a string
        """
        user_prompt = create_user_prompt(topic, subject, level, duration)
        enhanced_prompt = f"{user_prompt}\n\n**Curriculum Context:**\n{curriculum_context}\n\nEnsure the lesson aligns with the curriculum guidelines provided above."
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": enhanced_prompt}
                ],
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            raise Exception(f"Error generating lesson with context: {str(e)}")
