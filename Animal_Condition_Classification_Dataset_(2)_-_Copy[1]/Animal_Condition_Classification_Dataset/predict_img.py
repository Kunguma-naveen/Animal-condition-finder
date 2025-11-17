import os
import pygame
from gtts import gTTS
import speech_recognition as sr
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# ---------- Disease dictionary ----------
disease_symptoms = {
    "Parvovirus": ["vomiting", "diarrhoea", "fever", "not eating", "lethargy"],
    "Canine Distemper": ["fever", "vomiting", "diarrhoea", "coughing", "nasal discharge"],
    "Gastroenteritis": ["vomiting", "diarrhoea", "stomach pain", "not eating"],
    "Rabies": ["aggression", "drooling", "paralysis", "fearfulness"],
    "Tick Fever": ["fever", "lethargy", "anemia", "vomiting", "diarrhoea"]
}

# ---------- Functions ----------
def listen(prompt):
    """Listen to user speech and convert it to text"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print(prompt)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"🗣 You said: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Could not understand. Please try again.")
        return listen(prompt)
    except sr.RequestError:
        print("❌ Speech service unavailable. Please type the input.")
        return input(prompt)

def predict_disease(user_symptoms):
    """Match user symptoms to known diseases and return likely disease(s)"""
    user_symptoms_set = set([s.lower() for s in user_symptoms])
    scores = {}
    for disease, symptoms in disease_symptoms.items():
        match_count = len(user_symptoms_set.intersection([s.lower() for s in symptoms]))
        scores[disease] = match_count
    max_score = max(scores.values())
    likely_diseases = [d for d, score in scores.items() if score == max_score and score > 0]
    if not likely_diseases:
        return ["Unknown"]
    return likely_diseases

def speak(text, lang="en"):
    """Convert text to speech"""
    tts = gTTS(text=text, lang=lang)
    filename = "temp.mp3"
    tts.save(filename)
    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        continue
    pygame.mixer.quit()
    os.remove(filename)

def show_condition_image(diseases):
    """Display an image based on disease severity"""
    project_dir = os.path.dirname(os.path.abspath(__file__))
    # Dangerous diseases
    dangerous_diseases = ["Parvovirus", "Canine Distemper", "Rabies", "Tick Fever"]
    img_file = "safe.jpg"
    for d in diseases:
        if d in dangerous_diseases:
            img_file = "dangerous.jpg"
            break
    img_path = os.path.join(project_dir, "images", img_file)
    if os.path.exists(img_path):
        img = mpimg.imread(img_path)
        plt.imshow(img)
        plt.axis("off")
        plt.title(f"Predicted Disease(s): {', '.join(diseases)}")
        plt.show()
    else:
        print(f"❌ Image not found: {img_path}")

# ---------- Main ----------
def main():
    print("Enter details for prediction using voice:")

    # Get animal name
    animal = listen("Please say the Animal Name:")

    # Get 5 symptoms
    symptoms = []
    for i in range(1,6):
        symptom = listen(f"Please say Symptom {i}:")
        symptoms.append(symptom)

    # Predict disease(s)
    likely_diseases = predict_disease(symptoms)

    # Prepare output text
    symptom_text = ", ".join(symptoms)
    diseases_text = ", ".join(likely_diseases)

    # English TTS
    full_text_en = f"Animal Name: {animal}. Symptoms: {symptom_text}. Likely Disease(s): {diseases_text}."
    print("\n" + full_text_en)
    speak(full_text_en, lang="en")

    # Tamil TTS
    full_text_ta = f"விலங்கு பெயர்: {animal}. அறிகுறிகள்: {symptom_text}. முன்னிலை நோய்கள்: {diseases_text}."
    speak(full_text_ta, lang="ta")

    # Show condition image
    show_condition_image(likely_diseases)

if __name__ == "__main__":
    main()
