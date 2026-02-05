import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

def text_to_speech(text: str, output_file="output.wav"):
    engine.save_to_file(text, output_file)
    engine.runAndWait()
    print("🔊 Speech generated")
    