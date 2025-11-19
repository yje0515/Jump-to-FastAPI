from models import Question
from sqlalchemy.orm import Session

from datetime import datetime

from domain.question.question_schema import QuestionCreate

# 전체목록 + 페이징
def get_question_list(db:Session,skip:int=0,limit:int=10):
    _question_list = db.query(Question)\
        .order_by(Question.create_date.desc())\
        #.all()
    # + 페이징
    total = _question_list.count()
    question_list = _question_list.offset(skip).limit(limit).all()

    return total,question_list

# 단건조회
def get_question(db:Session,question_id:int):
    question=db.query(Question).get(question_id)
    return question

# 질문 등록
def create_question(db : Session, question_create : QuestionCreate):
    db_question = Question(subject=question_create.subject,
                           content=question_create.content,
                           create_date=datetime.now())
    db.add(db_question)
    db.commit()

