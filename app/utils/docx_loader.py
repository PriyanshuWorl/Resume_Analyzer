from docx import Document

class DOCLoader:
    @staticmethod
    def extract_text(file_path: str) -> str:

        document = Document(file_path)
        
        paragraphs = [
            para.text for para in document.paragraphs if para.text.strip()
        ]

        return "\n".join(paragraphs)