import speech_recognition as sr
import pyttsx3
import os
import cv2
import pywhatkit
import sys
import webbrowser
import wikipedia
import datetime
import time
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QMovie

# --- Voice Setup ---
def get_engine():
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', 160)
    return engine

def speak(audio):
    print(f"Nova: {audio}")
    engine = get_engine()
    engine.say(audio)
    engine.runAndWait()
    engine.stop()

# --- Signal Class ---
class Communicate(QtCore.QObject):
    update_gif_signal = QtCore.pyqtSignal(str)

comm = Communicate()

class NovaUI(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Nova AI")
        self.setFixedSize(450, 450)
        self.label = QtWidgets.QLabel(self)
        self.movie = QMovie("nova_idle.gif") 
        self.label.setMovie(self.movie)
        self.movie.setScaledSize(QtCore.QSize(300, 300))
        self.label.setGeometry(QtCore.QRect(75, 50, 300, 300))
        self.movie.start()
        comm.update_gif_signal.connect(self.update_gif)
        
    def update_gif(self, gif_path):
        if os.path.exists(gif_path):
            self.movie.stop()
            self.movie = QMovie(gif_path)
            self.movie.setScaledSize(QtCore.QSize(300, 300))
            self.label.setMovie(self.movie)
            self.movie.start()

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1.0
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception:
        return "none"
    return query.lower()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning Boss!")
    elif 12 <= hour < 18:
        speak("Good Afternoon Boss!")
    else:
        speak("Good Evening Boss!")
    speak("I am Nova. How are you Boss?")

# --- Main Logic ---
def run_nova():
    while True:
        wake_up = takeCommand()
        
        if 'hello nova' in wake_up or 'nova' in wake_up:
            comm.update_gif_signal.emit("nova_idle.gif")
            wishMe() 
            
            while True:
                query = takeCommand()

                if 'fine' in query or "i'm fine" in query:
                    speak("Ok Boss. I am so happy to hear that! How can I help you?")
                    comm.update_gif_signal.emit("nova_heart.gif")

                elif 'open youtube' in query:
                    speak("Ok Boss, opening YouTube.")
                    webbrowser.open("https://www.youtube.com")

                elif 'play' in query and 'song' in query:
                    song_name = query.replace('play', '').replace('song', '')
                    speak(f"Ok Boss, playing {song_name} on YouTube.")
                    pywhatkit.playonyt(song_name)

                elif 'open whatsapp' in query:
                    speak("Ok Boss, opening WhatsApp.")
                    webbrowser.open("https://web.whatsapp.com")

                elif 'open camera' in query:
                    speak("Ok Boss, opening camera.")
                    os.system("start microsoft.windows.camera:")

                elif 'who is your owner' in query or 'who created you' in query:
                    speak("Ok Boss. My owner is Himani Bahuguna. She is an MSc IT student.")

                # --- Shutdown with Password Logic ---
                elif 'shutdown' in query:
                    speak("Ok Boss, please tell me the password to shutdown the system.")
                    password = takeCommand()
                    if password == "1234" or "1234" in password:
                        speak("Password is correct. Goodbye Boss, system is shutting down.")
                        os.system("shutdown /s /t 1")
                    else:
                        speak("Wrong password Boss. Access denied.")

                elif 'sleep' in query:
                    speak("Ok Boss. I am going to sleep mode. Say Hello Nova to wake me up.")
                    comm.update_gif_signal.emit("nova_sleep.gif")
                    break 

                elif 'none' in query:
                    continue

                # --- Question Answering Logic (Speak First) ---
                else:
                    speak("Ok Boss, let me find the answer.")
                    try:
                        # Wikipedia se answer fetch karke bolna
                        results = wikipedia.summary(query, sentences=2)
                        speak("According to my research...")
                        speak(results)
                    except Exception:
                        # Agar wikipedia par nahi mila tab browser search
                        speak("I couldn't find a direct answer, let me search on Google for you.")
                        pywhatkit.search(query)

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ui = NovaUI()
    ui.show()
    
    import threading
    t1 = threading.Thread(target=run_nova)
    t1.daemon = True
    t1.start()
    
    sys.exit(app.exec_())
