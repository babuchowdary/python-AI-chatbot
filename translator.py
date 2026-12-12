from deep_translator import GoogleTranslator


LANGUAGE_CODES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml"
}


def translate_text(text, language):
    
    if language == "Engilsh":
        
        return text
    
    
    language_code = LANGUAGE_CODES.get(
        language,
        "en"
    )
    
    try:
        
        
        translated = GoogleTranslator(
            source="auto",
            target=language_code
        ).translate(text)
        
        
        return translated
    
    
    except Exception:
        
        return text
    
    
    