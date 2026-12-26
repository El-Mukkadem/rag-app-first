from fastapi import FastAPI,APIRouter, Depends, UploadFile, status
from fastapi.responses import JSONResponse
import os
from helpers.config import get_settings, Settings
from controllers import DataController, ProcessController, ProjectController
from models import ResponseEnums
import aiofiles
import logging
from routes.schemes.data import ProcessRequest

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


@data_router.post("/process/{project_id}")
async def process_endpoint(project_id: str, request: ProcessRequest):
    # Implementation for processing data
    file_id = request.file_id
    chunk_size = request.chunk_size
    overlap = request.overlap

    process_controller = ProcessController(project_id=project_id)
    file_content = process_controller.get_file_content(file_id=file_id)
    file_chunks = process_controller.process_file_content(
        file_content=file_content, 
        file_id=file_id,
        chunk_size=chunk_size,
        overlap=overlap
        )

    if chunk_size is None or len(file_chunks) == 0:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "message": ResponseEnums.PROCESSING_FAILED.value
            }
        )

    return file_chunks