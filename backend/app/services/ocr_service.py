from paddleocr import PaddleOCR

# Initialize PaddleOCR for English
ocr = PaddleOCR(use_angle_cls=True, lang='en')

def extract_text_from_image(image_path: str) -> dict:
    """
    Extract text from image using PaddleOCR
    
    Args:
        image_path: Path to image file
        
    Returns:
        dict with extracted text and confidence scores
    """
    try:
        result = ocr.ocr(image_path)
        
        # Extract text from result
        extracted_data = {
            "text": "",
            "raw_result": result,
            "confidence": []
        }
        
        if result:
            all_text = []
            for line in result:
                for word_info in line:
                    text = word_info[1]  # Text
                    confidence = word_info[2]  # Confidence score
                    all_text.append(text)
                    extracted_data["confidence"].append(confidence)
            
            extracted_data["text"] = " ".join(all_text)
        
        return extracted_data
    except Exception as e:
        return {
            "text": "",
            "error": str(e),
            "raw_result": None,
            "confidence": []
        }
