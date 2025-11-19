from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from domain.question import question_router
from domain.answer import answer_router
app = FastAPI()
origins = [
    "http://127.0.0.1:5173"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#@app.get("/hello")
#def hello():
#    return {"message":"안녕하씨오 파이보"}

# domain>question>question_router 에서 list 반환
app.include_router(question_router.router)
app.include_router(answer_router.router)