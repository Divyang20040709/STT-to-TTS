from stt.mic_recorder import record_audio
from stt.speech_to_text import speech_to_text
from llm.gemini_client import ask_gemini
from tts.text_to_speech import text_to_speech

def main():
    print("🎤 Press Enter to start recording")
    input()

    record_audio("input.wav", duration=5)

    print("📝 Converting speech to text...")
    user_text = speech_to_text("input.wav")
    print("🧑 You:", user_text)

    print("🤖 Gemini thinking...")
    reply = ask_gemini(user_text)
    print("🤖 Gemini:", reply)

    print("🔊 Speaking...")
    text_to_speech(reply, "output.wav")

if __name__ == "__main__":
    main()
