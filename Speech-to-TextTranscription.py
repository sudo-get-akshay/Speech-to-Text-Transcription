import speech_recognition as sr

def transcribe_from_microphone():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something... (Press Ctrl+C to stop)")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("Transcription:", text)
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError:
        print("Could not request results, check your internet connection.")

def transcribe_from_file(file_path):
    recognizer = sr.Recognizer()
    with sr.AudioFile(file_path) as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio)
        print("Transcription:", text)
    except sr.UnknownValueError:
        print("Could not understand the audio.")
    except sr.RequestError:
        print("API unavailable or connection issue.")

def main():
    print("=== Speech-to-Text Transcription Tool ===")
    print("1 Transcribe from microphone")
    print("2 Transcribe from audio file")
    choice = input("Choose option (1/2): ")

    if choice == "1":
        transcribe_from_microphone()
    elif choice == "2":
        file_path = input("Enter path to audio file (e.g., sample.wav): ")
        transcribe_from_file(file_path)
    else:
        print("Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    main()
