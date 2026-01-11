# Wiki Quiz App

A full-stack application that generates quizzes from Wikipedia articles using LLMs.

## Tech Stack
- Backend: FastAPI, PostgreSQL
- Frontend: React
- LLM: Gemini (via LangChain)
- Scraping: BeautifulSoup

## How to Run

### Backend
cd backend  
pip install -r requirements.txt  
uvicorn app.main:app --reload  

### Frontend
cd frontend  
npm install  
npm run dev  

Backend runs on http://localhost:8000  
Frontend runs on http://localhost:5173
