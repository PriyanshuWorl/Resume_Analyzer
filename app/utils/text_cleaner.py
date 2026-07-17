import re

class TextCleaner:

    @staticmethod
    def clean(text: str) -> str:

        text = text.replace("\r","\n")

        text = text.replace("\t"," ")

        text = re.sub(r"[ ]+"," ",text)

        text = re.sub(r"\n{2,}", "\n\n", text)

        return text.strip()