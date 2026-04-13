"""
FastAPI Application
Main API endpoints for lesson note generation.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from typing import Optional
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.generator import LessonGenerator
from src.formatter import LessonFormatter

app = FastAPI(
    title="AI Lesson Note Generator",
    description="Generate structured, curriculum-aligned lesson notes for teachers",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize generator
try:
    generator = LessonGenerator()
except ValueError as e:
    print(f"Warning: {e}")
    generator = None

formatter = LessonFormatter()


class LessonRequest(BaseModel):
    """Request model for lesson generation."""
    topic: str = Field(..., description="The lesson topic", example="Photosynthesis")
    subject: str = Field(..., description="The subject area", example="Integrated Science")
    level: str = Field(..., description="The class level", example="JHS 2")
    duration: str = Field(default="40 minutes", description="Lesson duration", example="40 minutes")
    difficulty: Optional[str] = Field(None, description="Difficulty level: beginner, intermediate, or advanced")
    format: str = Field(default="markdown", description="Output format: markdown, html, or json")


class LessonWithContextRequest(BaseModel):
    """Request model for lesson generation with curriculum context."""
    topic: str = Field(..., description="The lesson topic")
    subject: str = Field(..., description="The subject area")
    level: str = Field(..., description="The class level")
    duration: str = Field(default="40 minutes", description="Lesson duration")
    curriculum_context: str = Field(..., description="Additional curriculum information or guidelines")
    format: str = Field(default="markdown", description="Output format: markdown, html, or json")


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "AI Lesson Note Generator API",
        "version": "1.0.0",
        "endpoints": {
            "generate": "/generate-lesson",
            "generate_with_context": "/generate-lesson-context",
            "health": "/health",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "generator_initialized": generator is not None
    }


@app.post("/generate-lesson")
async def generate_lesson(request: LessonRequest):
    """
    Generate a structured lesson note.
    
    Returns lesson note in the specified format (markdown, html, or json).
    """
    if not generator:
        raise HTTPException(
            status_code=500,
            detail="Generator not initialized. Please check OpenAI API key configuration."
        )
    
    try:
        # Generate lesson note
        lesson_note = generator.generate_lesson(
            topic=request.topic,
            subject=request.subject,
            level=request.level,
            duration=request.duration,
            difficulty=request.difficulty
        )
        
        # Format response based on requested format
        if request.format == "html":
            html_content = formatter.to_html(lesson_note)
            return HTMLResponse(content=html_content)
        
        elif request.format == "json":
            structured_response = formatter.create_structured_response(
                lesson_note=lesson_note,
                topic=request.topic,
                subject=request.subject,
                level=request.level,
                duration=request.duration
            )
            return structured_response
        
        else:  # markdown (default)
            return {
                "lesson_note": lesson_note,
                "metadata": {
                    "topic": request.topic,
                    "subject": request.subject,
                    "level": request.level,
                    "duration": request.duration,
                    "difficulty": request.difficulty
                }
            }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-lesson-context")
async def generate_lesson_with_context(request: LessonWithContextRequest):
    """
    Generate a lesson note with additional curriculum context (RAG approach).
    
    This endpoint allows you to provide curriculum guidelines or additional
    context to ensure the lesson aligns with specific educational standards.
    """
    if not generator:
        raise HTTPException(
            status_code=500,
            detail="Generator not initialized. Please check OpenAI API key configuration."
        )
    
    try:
        # Generate lesson note with context
        lesson_note = generator.generate_with_context(
            topic=request.topic,
            subject=request.subject,
            level=request.level,
            curriculum_context=request.curriculum_context,
            duration=request.duration
        )
        
        # Format response
        if request.format == "html":
            html_content = formatter.to_html(lesson_note)
            return HTMLResponse(content=html_content)
        
        elif request.format == "json":
            structured_response = formatter.create_structured_response(
                lesson_note=lesson_note,
                topic=request.topic,
                subject=request.subject,
                level=request.level,
                duration=request.duration
            )
            return structured_response
        
        else:  # markdown
            return {
                "lesson_note": lesson_note,
                "metadata": {
                    "topic": request.topic,
                    "subject": request.subject,
                    "level": request.level,
                    "duration": request.duration
                }
            }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
