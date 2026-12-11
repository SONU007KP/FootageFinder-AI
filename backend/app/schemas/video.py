from pydantic import BaseModel

class VideoCreate(BaseModel):
    title: str
    description: str | None = None

class VideoResponse(BaseModel):
    id: int
    title: str
    description: str | None = None
    status: str

class VideoListResponse(BaseModel):
    limit: int
    offset: int
    videos: list[VideoResponse]