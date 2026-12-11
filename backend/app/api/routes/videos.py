from fastapi import APIRouter, Query, status, HTTPException
from app.schemas.video import VideoCreate, VideoResponse, VideoListResponse

router = APIRouter()

@router.get("/", response_model=VideoListResponse)
def get_videos(limit: int = Query(10, ge=0), offset: int = Query(0, ge=0)):
    return {
        "limit": limit,
        "offset": offset,
        "videos": []
    }


@router.get("/{video_id}", response_model=VideoResponse)
def get_video(video_id: int):
    if video_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Video not found"
        )
    return {
        "id": video_id,
        "title": "Nature Documentary",
        "description": "A documentary about wildlife.",
        "status": "uploaded"
    }


@router.post(
    "/",
    response_model=VideoResponse,
    status_code=status.HTTP_201_CREATED
)
def create_video(video: VideoCreate):
    return {
        "id": 1,
        "title": video.title,
        "description": video.description,
        "status": "uploaded"
    }


