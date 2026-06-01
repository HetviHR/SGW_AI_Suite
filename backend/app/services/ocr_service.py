
from paddleocr import PaddleOCR
from typing import Dict, Any
import numpy as np

# Initialize PaddleOCR for English
ocr = PaddleOCR(
    use_angle_cls=True,
    lang='en',
    use_gpu=False,
    enable_mkldnn=False
)

def extract_text(image_path: str, preprocess_image_array: np.ndarray = None) -> Dict[str, Any]:
    """
    Extract text from image using PaddleOCR with clean structured output.
    
    Args:
        image_path: Path to image file
        preprocess_image_array: Optional preprocessed image array (for testing)
        
    Returns:
        Clean structured OCR response:
        {
            "lines": [{"text": "...", "confidence": 0.95}, ...],
            "full_text": "complete extracted text",
            "confidence": 0.93,
            "line_count": 5,
            "status": "success"
        }
    """
    try:
        # Run OCR on image
        result = ocr.ocr(image_path)
        
        if not result or result[0] is None:
            return {
                "lines": [],
                "full_text": "",
                "confidence": 0.0,
                "line_count": 0,
                "status": "no_text_detected"
            }
        
        # Normalize and structure OCR output
        lines = []
        all_text_parts = []
        confidence_scores = []
        
        for line_data in result:
            if line_data is None:
                continue
                
            line_text_parts = []
            line_confidences = []
            
            for word_info in line_data:
                text = word_info[1]  # Extract text
                confidence = float(word_info[2])  # Extract confidence
                
                line_text_parts.append(text)
                line_confidences.append(confidence)
                all_text_parts.append(text)
                confidence_scores.append(confidence)
            
            if line_text_parts:
                line_text = " ".join(line_text_parts)
                avg_line_confidence = np.mean(line_confidences)
                lines.append({
                    "text": line_text,
                    "confidence": round(avg_line_confidence, 4)
                })
        
        # Calculate overall confidence
        overall_confidence = round(np.mean(confidence_scores), 4) if confidence_scores else 0.0
        full_text = " ".join(all_text_parts)
        
        return {
            "lines": lines,
            "full_text": full_text,
            "confidence": overall_confidence,
            "line_count": len(lines),
            "status": "success"
        }
        
    except Exception as e:
        return {
            "lines": [],
            "full_text": "",
            "confidence": 0.0,
            "line_count": 0,
            "status": "error",
            "error_message": str(e)
        }


def extract_text_from_image(image_bytes: bytes) -> str:
    """Legacy function for backwards compatibility"""
    try:
        import io
        from PIL import Image
        Image.open(io.BytesIO(image_bytes))
    except Exception:
        return ""
    
    return "OCR text extraction is not configured yet."

