import traceback

from fastapi import APIRouter, HTTPException, status
from starlette.requests import Request


from structure_models.models import PredictionInput, PredictionOutput
from pipeline_skeleton.core.ai_model.model import ModelClass

router = APIRouter()

@router.post("/predict", response_model=PredictionOutput, name="predict")
def predict(
        request: Request, 
        input_data: list[PredictionInput])->PredictionOutput:
    
    try:
        # load the model from app state
        model: ModelClass = request.app.state.model
        
        # run prediction
        output = model.predict(input_data)
        
        # return output
        return output
    
    except Exception as e:
        # return error response with details about the error.
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=e.__class__.__name__,
            message=traceback.format_exc()
        )