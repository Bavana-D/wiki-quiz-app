from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
import json
from .prompts import QUIZ_PROMPT, RELATED_PROMPT

llm = ChatGoogleGenerativeAI(
    model="gemini-pro",
    google_api_key="YOUR_GEMINI_API_KEY"
)

def generate_quiz(content):
    prompt = PromptTemplate.from_template(QUIZ_PROMPT)
    response = llm.invoke(prompt.format(content=content))
    return json.loads(response.content)

def generate_related_topics(content):
    prompt = PromptTemplate.from_template(RELATED_PROMPT)
    response = llm.invoke(prompt.format(content=content))
    return json.loads(response.content)
