from pydantic import BaseModel

class UnderstandRequest(BaseModel):
    text: str
    lang: str = "en"   # en | hi | mr | hinglish
