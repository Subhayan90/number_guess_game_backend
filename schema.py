from pydantic import BaseModel,Field

class NumberGuess(BaseModel):
    number: int | None = Field(description="Number entered by user",gt=-1,lt=1001,default=None)
    restart: bool = Field(description="Restart the game",default=False)