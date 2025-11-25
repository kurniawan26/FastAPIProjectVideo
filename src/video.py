from google import genai
import google.genai.types as types
import os
from dotenv import load_dotenv
from .prompt import prompt_video

from google.genai.types import GenerateContentConfig
import json

load_dotenv()
def review_video(video_path):
    """
    This function using for parse the video url that would be rating for each candidate
    
    :param video_path: Description
    """

    try:
        api_key = os.getenv("GENAI_API_KEY")
        client = genai.Client(api_key=api_key)
        prompt = prompt_video(video_path)
        response = client.models.generate_content(
        model='models/gemini-2.5-flash',
        contents=types.Content(
            parts=[
                types.Part(
                    file_data=types.FileData(file_uri=video_path),
                ),
                types.Part(text=prompt)
            ]
        ),
        config=GenerateContentConfig(
                            temperature=0,
                            top_k=1,
                            top_p=0,
                            seed=42
                        )
    )
        return response.text
    except Exception as e:
        error_message = f"Video tidak dapat diakses atau terjadi kesalahan dalam pemrosesan. Detail: {e}"
        data = {
            "nilai": None,  
            "analisa_review": error_message
        }
        json_string = json.dumps(data, indent=2)
        return f"```json\n{json_string}\n```"
    
        