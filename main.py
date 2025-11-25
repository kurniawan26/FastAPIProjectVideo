from fastapi import FastAPI
from pydantic import BaseModel
from src.video import review_video
app = FastAPI()


class VideoRequest(BaseModel):
    url_video: str

@app.post('/pitch')
async def pitch_video(video_data: VideoRequest):
    review = review_video(video_data.url_video)
    return {"message": "Pitch Video", "data": review}
