from fastapi import FastAPI,APIRouter, Depends, UploadFile, status
from fastapi.responses import JSONResponse
import os
from helpers.config import get_settings, Settings
from controllers import DataController
from controllers import ProjectController
from models import ResponseEnums
import aiofiles
import logging

logger = logging.getLogger("uvicorn.error")

data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api v1", "data"],
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file:UploadFile, app_settings: Settings = Depends(get_settings)):
    # Implementation for uploading data
    data_controller = DataController()
    is_valid, message = data_controller.validate_uploaded_file(file=file)

    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "message": message
                }
        )
    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    file_path,file_id = data_controller.get_unique_filepath(filename=file.filename, project_id=project_id)


    try:
        async with aiofiles.open(file_path, 'wb') as out_file:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):  # Read the file in chunks
                await out_file.write(chunk)
    except Exception as e:
        logger.error(f"Error occurred while uploading file: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "message": ResponseEnums.FILE_UPLOAD_FAILED.value,
                "error": str(e)
                }
        )

    return JSONResponse(
        
        content={
            "message": ResponseEnums.FILE_UPLOAD_SUCCESS.value,
            "file_id": file_id
            }

    )

  
