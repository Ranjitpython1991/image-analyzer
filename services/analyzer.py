from openai import OpenAI
from utils.encoder import encode_image_to_base64
import json
import logging
import os
from dotenv import load_dotenv
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

logger = logging.getLogger(__name__)


class ImageAnalyzer:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def analyze(self, image_bytes: bytes) -> dict:
        try:
            base64_image = encode_image_to_base64(image_bytes)

            prompt = (
                "You are an expert image analysis assistant.\n"
                "Analyze the image and respond ONLY with valid JSON. "
                "Do NOT include any explanation, markdown, or text outside the JSON object. "
                "If you cannot analyze, return a valid JSON object with empty fields.\n"
                "JSON format:\n"
                '{\n'
                '  "description": "",\n'
                '  "observations": [],\n'
                '  "issues": [],\n'
                '  "confidence": "",\n'
                '  "disclaimer": ""\n'
                '}\n'
            )

            response = self.client.chat.completions.create(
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
                temperature=0.2,
                max_tokens=800
            )

            content = response.choices[0].message.content
            if not content:
                logger.error("OpenAI API returned empty content.")
                raise ValueError("Empty response from OpenAI API.")

            # Remove Markdown code block markers if present
            content_clean = content.strip()
            if content_clean.startswith("```json"):
                content_clean = content_clean[7:]
            if content_clean.startswith("```"):
                content_clean = content_clean[3:]
            if content_clean.endswith("```"):
                content_clean = content_clean[:-3]
            content_clean = content_clean.strip()

            try:
                result = json.loads(content_clean)
            except Exception as e:
                logger.error(f"Invalid JSON from OpenAI: {content}")
                raise ValueError(f"Invalid JSON from OpenAI: {content}")

            logger.info("Analysis successful")
            return result

        except Exception as e:
            logger.error(f"Analysis error: {e}")
            raise