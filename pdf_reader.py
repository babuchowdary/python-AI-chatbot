from PyPDF2 import PdfReader


def extract_text_from_pdf(uploaded_file):
    
    try:
        
        reader = PdfReader(uploaded_file)
        
        tetx = ""
        
        for page in reader.pages:
            page_text = page.extract_text()
            
            if page_text:
                
                text += page_text + "/n"
                
            if not text.strip():
                
                return "No raadable text was found in this PDF."
            
            return text
        
    except Exception as e:
        
        return f"Error reading PDF: {e}"