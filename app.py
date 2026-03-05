from schema import NumberGuess
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from messages import msg2
from check_number import number_check,reset_lives
import random

app = FastAPI()

origins = ["http://localhost:5500"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


random_number = random.randint(0, 1000)

@app.get('/')
def home():
    return {"message":"Welcome to Number Guessing Game API"}

@app.post('/guess')
def guess_number(num: NumberGuess):

    global random_number
    if num.restart:
        reset_lives()
        random_number = random.randint(0, 1000)
        return JSONResponse(content={"message":"Game restarted! New random number generated.","status":"success"})
    
    check_num = number_check(num.number,random_number)

    
    lives = check_num[1]

    if check_num[0] == msg2:
        reset_lives()
        random_number = random.randint(0, 1000)
        return JSONResponse(content={"message":check_num[0],"lives":lives,"status":"success"})

    else:
        if lives < 0:
            return JSONResponse(content={"message":"Start the game again!","status":"failure"})
        if lives != 0:
            return JSONResponse(content={"message":check_num[0],"lives":lives,"status":"continue"})


        if lives == 0:
            return JSONResponse(content={"message":"Game Over! You've used all your lives.","lives":lives,"status":"failure","random_number":random_number})
    
        
    