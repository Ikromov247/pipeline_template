from pydantic import BaseModel, Field
from typing import Union, Optional
import datetime


class TrainingInput(BaseModel):
    NOTICE_NUMBER:str
    BASE_PRICE:str
    BIDDING_RATE:str
    A_VALUE:Optional[str]=Field(alias="A-VALUE") # you can add an alias for names with a dash
    REGION:str
    ADJUSTMENT_RATE:str
    LOWER_LIMIT:str

class PredictionInput(BaseModel):
    NOTICE_NUMBER:str
    BASE_PRICE:str
    BIDDING_RATE:str
    A_VALUE:Optional[str]=Field(alias="A-VALUE")
    REGION:str

class PredictionOutput(BaseModel):
    prediction:float

class HealthCheckOutput(BaseModel):
    status: str
    is_healthy: bool
    timestamp: datetime.datetime = datetime.datetime.now()