
import base64

def encode_image_to_base64(image_bytes: bytes) -> str:
    """
    Encode image bytes to a base64 string.
    """
    try:
        encoded_string = base64.b64encode(image_bytes).decode('utf-8')
        return encoded_string
    except Exception as e:
        print(f"Error encoding image: {e}")
        return ""