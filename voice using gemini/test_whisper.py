import whisper
from pathlib import Path

audio = Path(__file__).parent / "input.wav"

model = whisper.load_model("base")
print(model.transcribe(str(audio))["text"])
