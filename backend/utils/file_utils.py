import os
from typing import Tuple
from fastapi import UploadFile, HTTPException
from core.config import settings

class FileUtils:
    """Utility functions for file handling"""
    
    @staticmethod
    def validate_file(file: UploadFile) -> Tuple[bool, str]:
        """Validate uploaded file"""
        # Check file extension
        file_ext = os.path.splitext(file.filename)[1].lower()
        if file_ext not in settings.ALLOWED_EXTENSIONS:
            return False, f"File type {file_ext} not allowed. Allowed types: {', '.join(settings.ALLOWED_EXTENSIONS)}"
        
        return True, "Valid"
    
    @staticmethod
    async def read_file_content(file: UploadFile) -> bytes:
        """Read file content with size validation"""
        content = await file.read()
        
        if len(content) > settings.MAX_UPLOAD_SIZE:
            raise HTTPException(
                status_code=413,
                detail=f"File too large. Maximum size: {settings.MAX_UPLOAD_SIZE / (1024*1024)}MB"
            )
        
        return content
    
    @staticmethod
    def get_file_extension(filename: str) -> str:
        """Get file extension"""
        return os.path.splitext(filename)[1].lower()
