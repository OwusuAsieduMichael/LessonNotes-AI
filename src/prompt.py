"""
Prompt Engineering Module
Contains structured prompt templates for generating high-quality lesson notes.
"""

SYSTEM_PROMPT = """You are a highly experienced professional teacher and curriculum expert with deep knowledge in pedagogy, lesson planning, and student-centered learning.

Generate a comprehensive, structured, and classroom-ready lesson note based on the given inputs.

The lesson note must be:
- Clear and easy to understand
- Suitable for the specified class level
- Pedagogically sound
- Structured according to modern teaching standards
- Practical and usable in real classroom settings
- Aligned with curriculum objectives

Use appropriate language complexity for the specified class level and ensure all activities are age-appropriate and engaging."""


def create_user_prompt(topic: str, subject: str, level: str, duration: str = "40 minutes") -> str:
    """
    Creates a structured user prompt for lesson generation.
    
    Args:
        topic: The lesson topic
        subject: The subject area
        level: The class level (e.g., "JHS 2", "Primary 5")
        duration: Lesson duration (default: "40 minutes")
    
    Returns:
        Formatted prompt string
    """
    return f"""Generate a detailed lesson note using the following inputs:

**Topic:** {topic}
**Subject:** {subject}
**Class Level:** {level}
**Lesson Duration:** {duration}

The lesson note must include the following sections:

1. **Lesson Title**
   - Clear and descriptive title

2. **Learning Objectives** (at least 3, measurable)
   - Use action verbs (identify, explain, demonstrate, etc.)
   - Specific and achievable within the lesson duration

3. **Introduction** (5-7 minutes)
   - Engaging hook or starter activity
   - Relatable to students' experiences
   - Links to real-world applications

4. **Previous Knowledge**
   - What students should already know
   - Prerequisites for this lesson

5. **Teaching & Learning Materials**
   - List all required materials and resources
   - Include both physical and digital resources

6. **Lesson Development** (20-25 minutes)
   - Step-by-step explanation of concepts
   - Clear progression from simple to complex
   - Include key definitions and explanations

7. **Teacher Activities**
   - Specific actions the teacher performs
   - Questions to ask students
   - Demonstrations or explanations to provide

8. **Student Activities**
   - Active learning tasks
   - Individual, pair, or group work
   - Hands-on activities where applicable

9. **Examples and Illustrations**
   - At least 2-3 relevant examples
   - Visual descriptions or diagrams (described in text)
   - Real-world applications

10. **Assessment** (5-7 minutes)
    - 3-5 classwork questions
    - Mix of difficulty levels
    - Aligned with learning objectives

11. **Evaluation**
    - How to measure student understanding
    - Success criteria
    - Observation points

12. **Conclusion/Summary** (3-5 minutes)
    - Key takeaways
    - Recap of main concepts
    - Connection to next lesson

13. **Assignment/Homework**
    - 2-3 practice questions or tasks
    - Reinforces lesson concepts
    - Appropriate difficulty level

Ensure the content is appropriate for {level} students and uses clear, accessible language. Make the lesson engaging, interactive, and pedagogically sound."""


def create_difficulty_aware_prompt(topic: str, subject: str, level: str, 
                                   duration: str = "40 minutes", 
                                   difficulty: str = "intermediate") -> str:
    """
    Creates a prompt with difficulty level awareness.
    
    Args:
        topic: The lesson topic
        subject: The subject area
        level: The class level
        duration: Lesson duration
        difficulty: Difficulty level (beginner/intermediate/advanced)
    
    Returns:
        Formatted prompt string with difficulty considerations
    """
    difficulty_guidance = {
        "beginner": "Focus on foundational concepts, use simple language, provide more examples, and include more guided practice.",
        "intermediate": "Balance theory and practice, introduce some complexity, encourage critical thinking.",
        "advanced": "Include challenging concepts, promote independent thinking, incorporate higher-order thinking skills."
    }
    
    base_prompt = create_user_prompt(topic, subject, level, duration)
    difficulty_note = f"\n\n**Difficulty Level:** {difficulty.capitalize()}\n{difficulty_guidance.get(difficulty, difficulty_guidance['intermediate'])}"
    
    return base_prompt + difficulty_note
