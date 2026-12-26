from enum import Enum

class ResponseEnums(Enum):
    SUCCESS = "Success"
    FAILURE = "Failure"
    FILE_TYPE_NOT_ALLOWED = "File type not allowed"
    FILE_SIZE_EXCEEDED = "File size exceeded"
    FILE_UPLOAD_FAILED = "File upload failed"
    FILE_UPLOAD_SUCCESS = "File uploaded successfully"
    PROCESSING_FAILED = "File processing failed"