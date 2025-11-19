from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
#from models import Question
from domain.question import question_schema,question_crud
from database import get_db # db.close()

from starlette import status
router = APIRouter(
    prefix="/api/question",
)

# 질문 리스트 + 페이징
# selectAllList 를 반환하게 처리했다!
# -> response_model : Question 스키마로 구성된 리스트를 반환
@router.get("/list", response_model=question_schema.QuestionList)
def question_list(db: Session = Depends(get_db),
                  page: int = 0, size: int = 10):
    total, _question_list = question_crud.get_question_list(
        db, skip=page*size, limit=size)
    return {
        'total': total,
        'question_list': _question_list
    }

# 질문 단건조회
@router.get("/detail/{question_id}",response_model=question_schema.Question)
def question_detail(question_id:int,db:Session=Depends(get_db)):
    question = question_crud.get_question(db,question_id=question_id)
    return question

# 질문 등록
@router.post("/create", status_code=status.HTTP_204_NO_CONTENT)
def question_create(_question_create: question_schema.QuestionCreate,
                    db: Session = Depends(get_db)):
    question_crud.create_question(db=db, question_create=_question_create)