from PIL import Image
import pytesseract

def extract_text_image(uploaded_file):
    
    try:
        
        image = Image.open(uploaded_file)
        
        text = pytesseract.image_to_string(image)
        
        if not text.strip():
            
            
            return "No readable ext found in the image."
        
        return text
    
    except Exception as e:
        
        
        return f"Error reading image: {e}"