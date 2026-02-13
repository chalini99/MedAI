import io
from typing import Optional
import pdfplumber
from PIL import Image
import pytesseract
import cv2
import numpy as np

class OCRService:
    """Service for extracting text from PDF and image files"""
    
    @staticmethod
    def preprocess_image(image: Image.Image) -> Image.Image:
        """Apply OpenCV preprocessing to improve OCR accuracy"""
        # Convert PIL Image to numpy array
        img_array = np.array(image)
        
        # Convert to grayscale
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        
        # Apply thresholding
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(thresh)
        
        # Convert back to PIL Image
        return Image.fromarray(denoised)
    
    @staticmethod
    def extract_from_pdf(file_content: bytes) -> str:
        """Extract text from PDF using pdfplumber"""
        try:
            text = ""
            with pdfplumber.open(io.BytesIO(file_content)) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            return text.strip()
        except Exception as e:
            raise Exception(f"PDF extraction failed: {str(e)}")
    
    @staticmethod
    def extract_from_image(file_content: bytes) -> str:
        """Extract text from image using pytesseract with preprocessing"""
        try:
            image = Image.open(io.BytesIO(file_content))
            
            # Preprocess image
            processed_image = OCRService.preprocess_image(image)
            
            # Extract text
            text = pytesseract.image_to_string(processed_image)
            return text.strip()
        except Exception as e:
            raise Exception(f"Image OCR failed: {str(e)}")
    
    @staticmethod
    def extract_text(file_content: bytes, filename: str) -> str:
        """Extract text based on file type"""
        file_ext = filename.lower().split('.')[-1]
        
        if file_ext == 'pdf':
            return OCRService.extract_from_pdf(file_content)
        elif file_ext in ['png', 'jpg', 'jpeg']:
            return OCRService.extract_from_image(file_content)
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
