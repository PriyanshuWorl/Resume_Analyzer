import fitz

class PDFLoader:

    @staticmethod
    def extract_text(file_path: str):
        text = []

        with fitz.open(file_path) as pdf:
            for page in pdf:
                text.append(page.get_text())
        
        return "\n".join(text)