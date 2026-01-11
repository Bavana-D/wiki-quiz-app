from sqlalchemy.orm import Session
from .models import Quiz

def create_quiz(db: Session, data):
    quiz = Quiz(**data)
    db.add(quiz)
    db.commit()
    db.refresh(quiz)
    return quiz

def get_all_quizzes(db: Session):
    return db.query(Quiz).all()

def get_quiz(db: Session, quiz_id: int):
    return db.query(Quiz).filter(Quiz.id == quiz_id).first()
