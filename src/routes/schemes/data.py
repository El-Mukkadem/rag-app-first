from pydantic import BaseModel
from typing import  Optional

class ProcessRequest(BaseModel):
    file_id: str
    chunk_size: Optional[int] = 100  # Default chunk size 100
    overlap: Optional[int] = 20  # Default overlap 20
    do_reset: Optional[int] = 0  # Default reset to 0 "false"
    
