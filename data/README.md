# Curriculum Data

This directory is for storing curriculum documents and educational standards.

## Usage

Place curriculum documents here to enable RAG (Retrieval-Augmented Generation) features:

- Ghana Education Service syllabi
- Subject-specific guidelines
- Assessment frameworks
- Teaching standards

## File Format

Supported formats:
- `.txt` - Plain text
- `.md` - Markdown
- `.pdf` - PDF documents (requires additional processing)

## Example Structure

```
data/
├── ghana_curriculum/
│   ├── jhs_science.txt
│   ├── jhs_mathematics.txt
│   └── primary_english.txt
├── teaching_standards/
│   └── pedagogy_guidelines.md
└── README.md
```

## Integration

To use curriculum context in lesson generation, use the `/generate-lesson-context` endpoint with the curriculum content.
