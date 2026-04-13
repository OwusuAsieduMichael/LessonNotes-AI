"""
Simple test script for the API
Run this after starting the server to test functionality.
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health check endpoint."""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_generate_lesson():
    """Test lesson generation endpoint."""
    print("Testing lesson generation...")
    
    payload = {
        "topic": "Fractions",
        "subject": "Mathematics",
        "level": "Primary 5",
        "duration": "40 minutes",
        "format": "json"
    }
    
    response = requests.post(
        f"{BASE_URL}/generate-lesson",
        json=payload
    )
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Topic: {data['metadata']['topic']}")
        print(f"Subject: {data['metadata']['subject']}")
        print(f"Level: {data['metadata']['level']}")
        print(f"\nLesson Note Preview (first 500 chars):")
        print(data['lesson_note'][:500] + "...\n")
    else:
        print(f"Error: {response.text}\n")

def test_generate_with_difficulty():
    """Test lesson generation with difficulty level."""
    print("Testing lesson generation with difficulty level...")
    
    payload = {
        "topic": "Photosynthesis",
        "subject": "Integrated Science",
        "level": "JHS 2",
        "duration": "40 minutes",
        "difficulty": "intermediate",
        "format": "markdown"
    }
    
    response = requests.post(
        f"{BASE_URL}/generate-lesson",
        json=payload
    )
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Generated lesson with {data['metadata']['difficulty']} difficulty")
        print(f"Preview: {data['lesson_note'][:300]}...\n")
    else:
        print(f"Error: {response.text}\n")

if __name__ == "__main__":
    print("=" * 60)
    print("AI Lesson Note Generator - API Tests")
    print("=" * 60 + "\n")
    
    try:
        test_health()
        test_generate_lesson()
        test_generate_with_difficulty()
        
        print("=" * 60)
        print("All tests completed!")
        print("=" * 60)
    
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to API.")
        print("Make sure the server is running: uvicorn api.main:app --reload")
    except Exception as e:
        print(f"Error: {e}")
