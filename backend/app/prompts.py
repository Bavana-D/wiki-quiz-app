QUIZ_PROMPT = """
Generate 5 to 10 multiple choice questions using ONLY the content below.

Each question must include:
- question
- 4 options
- correct answer
- difficulty (easy, medium, hard)
- explanation

Content:
{content}

Return STRICT JSON.
"""

RELATED_PROMPT = """
Suggest 3 to 5 related Wikipedia topics for further reading.

Content:
{content}

Return ONLY a JSON list.
"""
