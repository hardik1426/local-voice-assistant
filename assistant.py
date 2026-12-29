import ollama
import pyttsx3
import sounddevice as sd
from faster_whisper import WhisperModel
import webbrowser
from datetime import datetime

stt = WhisperModel("tiny", compute_type="int8")
messages = []

def listen():
    input("\nPress Enter, then speak for 5 seconds...")
    audio = sd.rec(5 * 16000, samplerate=16000, channels=1, dtype="float32")
    sd.wait()
    segments, _ = stt.transcribe(audio.flatten(), language="en")
    return " ".join(s.text for s in segments).strip()

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
def run_command(text):
    text = text.lower()
    if "open youtube" in text:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"
    if "open google" in text:
        webbrowser.open("https://google.com")
        return "Opening Google"
    if "what time" in text:
        return datetime.now().strftime("It is %I:%M %p")
    return None

while True:
    question = listen()
    print("You:", question)
    if not question:
        continue
    if "bye" in question.lower():
        break
    result = run_command(question)
    if result:
        print("AI:", result)
        speak(result)
        continue
    messages.append({"role": "user", "content": question})
    response = ollama.chat(model="llama3", messages=messages)
    answer = response["message"]["content"]
    messages.append({"role": "assistant", "content": answer})

    print("AI:", answer)
    speak(answer)