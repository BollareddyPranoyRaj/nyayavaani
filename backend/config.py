import os
from pathlib import Path
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent.parent
GENERATED_FIRS_DIR = BASE_DIR / "generated_firs"
SAMPLE_AUDIO_DIR = BASE_DIR / "sample_audio"

GENERATED_FIRS_DIR.mkdir(exist_ok=True)
SAMPLE_AUDIO_DIR.mkdir(exist_ok=True)

# Auto-load .env file if it exists
env_file = BASE_DIR / ".env"
if env_file.exists():
    with open(env_file) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ[k.strip()] = v.strip()

class Settings(BaseModel):
    PROJECT_NAME: str = "NyayaVaani - AI Vernacular Telephonic FIR & Legal First-Responder"
    VERSION: str = "2.0.0"

    # Google Gemini 2.5 Multi-Modal Brain
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

settings = Settings()
