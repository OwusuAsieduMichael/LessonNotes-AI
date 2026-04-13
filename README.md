# AI Lesson Note Generator

An intelligent AI-powered system that generates structured, curriculum-aligned lesson notes for teachers.

## Features

- Automated lesson plan generation
- Curriculum-aligned content
- Multiple subjects and class levels support
- Structured pedagogical format
- RESTful API
- Export capabilities

## Tech Stack

- **Backend**: FastAPI (Python)
- **AI**: OpenAI GPT-4
- **Frontend**: React (optional)

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Add your OpenAI API key
```

3. Run the API:
```bash
uvicorn api.main:app --reload
```

4. Access API docs: `http://localhost:8000/docs`

## API Usage

```bash
curl -X POST "http://localhost:8000/generate-lesson" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Photosynthesis",
    "subject": "Integrated Science",
    "level": "JHS 2",
    "duration": "40 minutes"
  }'
```

## Project Structure

```
ai-lesson-generator/
├── src/
│   ├── prompt.py          # Prompt templates
│   ├── generator.py       # LLM integration
│   └── formatter.py       # Output formatting
├── api/
│   └── main.py           # FastAPI application
├── data/                 # Curriculum data
├── frontend/             # React UI (optional)
├── requirements.txt
└── .env
```

## License

MIT
