import os
import base64
import logging
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(title="Image Analyzer API")

# Set OpenAI API key
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=os.environ['OPENAI_API_KEY'])

def encode_image(file_path: str) -> str:
    """
    Encode image to base64 string.
    """
    try:
        with open(file_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode("utf-8")
    except Exception as e:
        logger.error(f"Failed to encode image: {e}")
        raise

def analyze_image(file_path: str) -> str:
    """
    Analyze image using GPT-4o multimodal model.
    """
    try:
        base64_image = encode_image(file_path)
        prompt = """
        You are an expert image analysis assistant.
        Analyze the image and provide:
        1. Image Description
        2. Key Observations
        3. Possible Issues (if any)
        4. Confidence Level (Low/Medium/High)
        5. Disclaimer: identify if the analysis is based on limited information or if there are uncertainties.
        Be clear, structured, and concise.
        """
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}",
                                "detail": "high"
                            }
                        }
                    ]
                }
            ],
            max_tokens=1000,
            temperature=0.2
        )
        result = response.choices[0].message.content
        logger.info("Image analysis completed successfully")
        return result
    except Exception as e:
        logger.error(f"Error analyzing image: {e}")
        return "Error: Unable to analyze image."

def explain_simple(text: str) -> str:
    """
    Convert technical output into simple explanation.
    """
    try:
        prompt = f"""
        Explain the following in very simple terms (like for a beginner):
        {text}
        """
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300,
            temperature=0.5
        )
        return response.choices[0].message.content
    except Exception as e:
        logger.error(f"Error simplifying explanation: {e}")
        return "Error: Unable to simplify explanation."

@app.post("/analyze-image/")
async def analyze_image_endpoint(file: UploadFile = File(...)):
    try:
        # Save uploaded file temporarily
        temp_path = f"temp_{file.filename}"
        with open(temp_path, "wb") as f:
            f.write(await file.read())
        logger.info(f"Received file: {file.filename}")
        analysis = analyze_image(temp_path)
        simple_explanation = explain_simple(analysis)
        os.remove(temp_path)
        return JSONResponse({
            "detailed_analysis": analysis,
            "simple_explanation": simple_explanation
        })
    except Exception as e:
        logger.error(f"API error: {e}")
        raise HTTPException(status_code=500, detail="Failed to analyze image.")

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting Image Analyzer API...")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
