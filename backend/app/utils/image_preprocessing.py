import cv2
import numpy as np
from PIL import Image, ImageEnhance
import io


def preprocess_image(image_path: str) -> np.ndarray:
    """
    Apply preprocessing pipeline to improve OCR accuracy:
    - Grayscale conversion
    - Thresholding (Otsu's method)
    - Denoising
    - Contrast enhancement
    
    Args:
        image_path: Path to image file
        
    Returns:
        Preprocessed image as numpy array
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Could not read image: {image_path}")
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Apply Gaussian blur for denoising
        denoised = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # Apply Otsu's thresholding
        _, thresh = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Optional: Apply morphological operations for better text connectivity
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
        processed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
        
        # Optional: Sharpen the image
        kernel_sharp = np.array([[-1, -1, -1],
                                 [-1,  9, -1],
                                 [-1, -1, -1]])
        sharpened = cv2.filter2D(processed, -1, kernel_sharp)
        
        return sharpened
    except Exception as e:
        raise Exception(f"Image preprocessing failed: {str(e)}")


def get_raw_image(image_path: str) -> np.ndarray:
    """Get raw image without preprocessing"""
    try:
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Could not read image: {image_path}")
        return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    except Exception as e:
        raise Exception(f"Failed to load image: {str(e)}")
