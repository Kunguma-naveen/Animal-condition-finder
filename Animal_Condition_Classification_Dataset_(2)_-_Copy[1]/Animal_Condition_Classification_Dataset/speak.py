from gtts import gTTS
import pygame
import time
import os

def speak(text, lang="en", filename="output.mp3"):
    """Convert text to speech and play it"""
    # Create speech file
    tts = gTTS(text=text, lang=lang)
    tts.save(filename)

    # Initialize pygame mixer
    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    # Wait until playback finishes
    while pygame.mixer.music.get_busy():
        time.sleep(0.5)

    pygame.mixer.quit()
    os.remove(filename)  # cleanup


if __name__ == "__main__":
    prediction = "The animal is showing symptoms of an infection, which indicates that its health condition is dangerous. Immediate attention and appropriate care are recommended to ensure the well-being of the animal and to prevent any serious complications."

    print("🔊 Speaking in English...")
    speak(prediction, lang="en", filename="output_en.mp3")

    print("🔊 Speaking in Tamil...")
    speak("விலங்கு தொற்று அறிகுறிகளை காட்டுகிறது, இது அதன் சுகாதார நிலை ஆபத்தானதாக இருக்கும் என்பதை குறிக்கிறது. விலங்கின் நலனுக்காக உடனடி கவனம் மற்றும் பொருத்தமான சிகிச்சை வழங்கப்பட வேண்டும், மேலும் எந்தவொரு தீவிர சிக்கலையும் தவிர்க்க முடியும்.", 
          lang="ta", filename="output_ta.mp3")

