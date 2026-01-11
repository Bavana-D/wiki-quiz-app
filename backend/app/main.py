from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import engine, SessionLocal
from . import models, scraper, llm, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Wiki Quiz API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/generate")
def generate_quiz(url: str, db: Session = Depends(get_db)):
    scraped = scraper.scrape_wikipedia(url)

    quiz_data = llm.generate_quiz(scraped["content"])
    related = llm.generate_related_topics(scraped["content"])

    data = {
        "url": url,
        "title": scraped["title"],
        "summary": scraped["content"][:300],
        "content": scraped["content"],
        "quiz": quiz_data,
        "related_topics": related
    }

    return crud.create_quiz(db, data)

@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    return crud.get_all_quizzes(db)

@app.get("/quiz/{quiz_id}")
def get_quiz(quiz_id: int, db: Session = Depends(get_db)):
    return crud.get_quiz(db, quiz_id)
