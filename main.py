import speech_recognition as sr
import subprocess
import os
import time
import pywhatkit
import datetime


# dictionary of the numbers
contact = {
    "me": "+918447135655",
    "home": "+919911745621",
    "aqdass": "+918287379476",
    "bhavya mehta": "+919711474796",
    "harender": "+918930062250",
    "priyanshu": "+918376073751"
    }


# send function fort whatsapp
def send_whatsapp_message(name):
    if name in contact:
        phone_number = contact[name]
        
        speak("what message shoud i have to send?")
        time.sleep(1.5)
        
        message = take_command()
        
        if not message:
            speak("I did not hear anything. Please try again.")
            return 
        
        now = datetime.datetime.now()
        hour = now.hour
        minute = now.minute +1
        
        pywhatkit.sendwhatmsg(phone_number, message, hour,minute)
        
        speak("message sent successfully")
    else:
        speak("contact not found")
        
        
        
# ---------------- SPEAK FUNCTION (Stable Windows TTS) ----------------

def speak(text):
    command = (
        'PowerShell -Command "Add-Type -AssemblyName System.Speech; '
        f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\');"'
    )
    os.system(command)

# ---------------- VOICE INPUT ----------------

def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            return ""

    try:
        print("Recognizing...")
        command = r.recognize_google(audio)
        command = command.lower()
        print("You said:", command)
        return command
    except:
        return ""

# ---------------- BROWSER PATHS ----------------

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
brave_path = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"

# ---------------- OPEN FUNCTIONS ----------------

def open_google():
    speak("Opening Google")
    time.sleep(1)
    subprocess.Popen([chrome_path, "https://www.google.com"])

def open_whatsapp():
    speak("Opening WhatsApp")
    time.sleep(1)
    subprocess.Popen([chrome_path, "https://web.whatsapp.com"])

def open_youtube():
    speak("Opening YouTube")
    time.sleep(1)
    subprocess.Popen([chrome_path, "https://www.youtube.com"])

def open_linkedin():
    speak("Opening LinkedIn")
    time.sleep(1)
    subprocess.Popen([chrome_path, "https://www.linkedin.com"])
    
def open_udemy():
    speak("opening udemy")
    time.sleep(1)
    subprocess.Popen([chrome_path, "https://www.udemy.com"])

def open_brave():
    speak("Opening Brave Browser")
    time.sleep(1)
    subprocess.Popen(brave_path)

# ---------------- COMMAND HANDLER ----------------

def handle_command(command):

    command = command.replace("alexa", "").strip()

    if "google" in command:
        open_google()

    elif "whatsapp" in command:
        open_whatsapp()

    elif "youtube" in command:
        open_youtube()

    elif "linkedin" in command:
        open_linkedin()

    elif "brave" in command:
        open_brave()
        
    elif "udemy" in command:
        open_udemy()
        
    elif "send message to" in command:
        name = command.replace("send message to", "").strip()
        send_whatsapp_message(name)
        
        
    elif "close browser" in command or "close chrome" in command:
        speak("closing the browser")
        os.system("taskkill /f /im chrome.exe")
        
        
    elif "close brave" in command:
        speak("Closing Brave browser")
        os.system("taskkill /f /im brave.exe")
        
        
        
    elif "close all browsers" in command:
        speak("Closing all browsers")

        os.system("taskkill /f /im chrome.exe")
        os.system("taskkill /f /im brave.exe")
        os.system("taskkill /f /im msedge.exe")
        speak("All browsers closed")
    
    
    elif "restart" in command:
        speak("are you sure want to Restart the system?")
        time.sleep(1)
        
        confirm = take_command()
        
        if "yes" in confirm or "yeah" in confirm or "confirm" in confirm:
            speak("resarting the system")
            os.system("shutdown /r /t 0")
            
        elif "no" in confirm or "cancel" in confirm or "stop" in confirm:
            speak("shutdown cancelled")
            
        else:
            speak("i did not understand. close cancelled for safety.")    
    
    
    elif "shutdown" in command:
        speak("Are you sure you want to shut down?")
        time.sleep(1)

        confirm = take_command()

        if not confirm:
           speak("I did not hear anything. Shutdown cancelled.")
           return

        confirm = confirm.lower()
        print("Confirm heard:", confirm)  # Debug line

        if any(word in confirm for word in ["yes", "yeah", "yup", "confirm", "sure"]):
           speak("Shutting down the system")
           time.sleep(1)
           os.system("shutdown /s /t 0")

        elif any(word in confirm for word in ["no", "cancel", "stop", "don't"]):
           speak("Shutdown cancelled")
        
        else:
           speak("i did not understand. shutdown cancelled for safety")

      
    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        exit()
    else:
        speak("yes sir bolo")
        






# ---------------- MAIN LOOP ----------------

if __name__ == "__main__":
    speak("i am ready")

    while True:
        command = take_command()

        if command:
            handle_command(command)
            time.sleep(1)







