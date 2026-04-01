
from fastapi import FastAPI, UploadFile, File, HTTPException
from services.analyzer import ImageAnalyzer
from models.response import APIResponse, AnalysisResult
import logging

app = FastAPI(title="Image Analysis API")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

analyzer = ImageAnalyzer()

ALLOWED_TYPES = ["image/jpeg", "image/png","image/jpg"]


@app.post("/analyze", response_model=APIResponse)
async def analyze(file: UploadFile = File(...)):
    try:
        # Step 1: Validate file type
        if file.content_type not in ALLOWED_TYPES:
            raise HTTPException(status_code=400, detail="Invalid file type")

        # Step 2: Read file
        image_bytes = await file.read()

        # Step 3: Validate size (5MB)
        if len(image_bytes) > 5 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File too large")

        # Step 4: Process image
        result_dict = analyzer.analyze(image_bytes)

        # Step 5: Validate response structure
        result = AnalysisResult(**result_dict)

        # Step 6: Return response
        return APIResponse(
            status="success",
            data=result
        )

    except HTTPException as e:
        raise e

    except Exception as e:
        logger.error(f"API error: {e}")
        return APIResponse(
            status="error",
            message="Internal server error"
        )