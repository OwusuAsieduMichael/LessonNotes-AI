"""
Post-processing and Formatting Module
Handles output formatting and structuring.
"""

import markdown
from typing import Dict, Any
import re


class LessonFormatter:
    """Handles formatting and structuring of lesson notes."""
    
    @staticmethod
    def to_html(lesson_note: str) -> str:
        """
        Convert markdown lesson note to HTML.
        
        Args:
            lesson_note: Lesson note in markdown format
        
        Returns:
            HTML formatted lesson note
        """
        html = markdown.markdown(
            lesson_note,
            extensions=['extra', 'nl2br', 'sane_lists']
        )
        
        # Add basic styling
        styled_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Lesson Note</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    max-width: 900px;
                    margin: 0 auto;
                    padding: 20px;
                    color: #333;
                }}
                h1 {{
                    color: #2c3e50;
                    border-bottom: 3px solid #3498db;
                    padding-bottom: 10px;
                }}
                h2 {{
                    color: #34495e;
                    margin-top: 30px;
                    border-left: 4px solid #3498db;
                    padding-left: 10px;
                }}
                h3 {{
                    color: #555;
                }}
                ul, ol {{
                    margin-left: 20px;
                }}
                strong {{
                    color: #2c3e50;
                }}
                .section {{
                    margin-bottom: 25px;
                }}
                @media print {{
                    body {{
                        max-width: 100%;
                    }}
                }}
            </style>
        </head>
        <body>
            {html}
        </body>
        </html>
        """
        return styled_html
    
    @staticmethod
    def extract_sections(lesson_note: str) -> Dict[str, str]:
        """
        Extract individual sections from the lesson note.
        
        Args:
            lesson_note: Complete lesson note text
        
        Returns:
            Dictionary with section names as keys and content as values
        """
        sections = {}
        
        # Common section headers
        section_patterns = [
            r'\*\*Lesson Title\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Learning Objectives\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Introduction\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Previous Knowledge\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Teaching & Learning Materials\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Lesson Development\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Teacher Activities\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Student Activities\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Examples and Illustrations\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Assessment\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Evaluation\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Conclusion/Summary\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
            r'\*\*Assignment/Homework\*\*:?\s*(.*?)(?=\n\*\*|\n##|\Z)',
        ]
        
        for pattern in section_patterns:
            match = re.search(pattern, lesson_note, re.DOTALL | re.IGNORECASE)
            if match:
                section_name = pattern.split(r'\\*\\*')[1].split(r'\\*\\*')[0]
                sections[section_name] = match.group(1).strip()
        
        return sections
    
    @staticmethod
    def create_structured_response(
        lesson_note: str,
        topic: str,
        subject: str,
        level: str,
        duration: str
    ) -> Dict[str, Any]:
        """
        Create a structured JSON response with metadata.
        
        Args:
            lesson_note: Generated lesson note
            topic: Lesson topic
            subject: Subject area
            level: Class level
            duration: Lesson duration
        
        Returns:
            Structured dictionary with lesson data
        """
        return {
            "metadata": {
                "topic": topic,
                "subject": subject,
                "level": level,
                "duration": duration
            },
            "lesson_note": lesson_note,
            "sections": LessonFormatter.extract_sections(lesson_note),
            "format": "markdown"
        }
