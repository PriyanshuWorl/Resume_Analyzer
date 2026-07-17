from pathlib import Path

from app.utils.pdf_loader import *
from app.utils.docx_loader import *
from app.utils.text_cleaner import *

class ParserService:

    SUPPORTED_FILE_TYPES = {
        ".pdf": PDFLoader,
        ".docx": DOCLoader
    }

    def parse(self, file_path: str) -> str:

        extension = Path(file_path).suffix.lower()
        if extension not in self.SUPPORTED_FILE_TYPES:
            raise ValueError(f"Unsupported file type: {extension}")
        
        loader = self.SUPPORTED_FILE_TYPES[extension]

        raw_text = loader.extract_text(file_path)

        return TextCleaner.clean(raw_text)
    
parser_service = ParserService()
