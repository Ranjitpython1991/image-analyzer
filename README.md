# Image Analyzer API

A FastAPI-based application for analyzing images using OpenAI's GPT-4o multimodal model. Upload an image and receive a detailed analysis and observations in JSON format.

## Features
- Upload JPEG or PNG images for analysis
- Uses OpenAI GPT-4o for image understanding
- Returns structured JSON with description, observations, issues, confidence, and disclaimer
- Input validation (file type, size)
- Robust error handling and logging

## Requirements
- Python 3.8+
- FastAPI
- Uvicorn
- openai
- python-dotenv

## Setup
1. **Clone the repository:**
   ```sh
   git clone https://github.com/Ranjitpython1991/image-analyzer.git
   cd image-analyzer
   ```
2. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```
3. **Set up your OpenAI API key:**
   - Create a `.env` file in the project root:
     ```env
     OPENAI_API_KEY=your_openai_api_key_here
     ```

## Running the API
Start the server with:
```sh
uvicorn main:app --reload
```

## API Usage
### Analyze Image
- **Endpoint:** `/analyze`
- **Method:** POST
- **Request:** Multipart form with an image file (field name: `file`)
- **Response:**
  - `status`: "success" or "error"
  - `data`: AnalysisResult object (on success)
  - `message`: Error message (on error)

#### Example (using curl):
```sh
curl -X POST "http://127.0.0.1:8000/analyze" -F "file=@path_to_image.jpg"
```

## File Structure
- `main.py` - FastAPI app and endpoint
- `services/analyzer.py` - Image analysis logic
- `utils/encoder.py` - Image base64 encoding
- `models/response.py` - Pydantic models for API responses

## Notes
- Only JPEG and PNG images up to 5MB are accepted.
- No test.py is used or required.
- For API documentation, visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## License
MIT
