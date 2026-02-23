"""
Jarvis - Personal Voice Assistant for Fatimah ma'am
Install: pip install speechRecognition sounddevice scipy comtypes

Note: Uses Windows SAPI5 for voice output (works on Python 3.14)
Uses sounddevice for microphone input
Uses Google Speech Recognition for voice input
"""

import datetime
import webbrowser
import random
import subprocess
import sys
import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np
import speech_recognition as sr
import os
import tempfile
import time
import comtypes.client

# ============ TEXT-TO-SPEECH SETUP (Windows SAPI5) ============
# Create SAPI voice object directly - works on Python 3.14
speaker = comtypes.client.CreateObject("SAPI.SpVoice")

# Set voice properties for natural speech
speaker.Volume = 100  # Full volume (0-100)
speaker.Rate = 0      # Normal speed (-10 to 10)

# Get available voices and select best one
try:
    voices = speaker.GetVoices()
    if voices.Count > 0:
        # Select first available voice (usually Microsoft David/Zira)
        speaker.Voice = voices.Item(0)
        print(f"[Voice selected: {speaker.Voice.GetAttribute('Name')}]")
except Exception as e:
    print(f"[Voice setup note: {e}]")


def speak(text):
    """
    Convert text to speech using Windows SAPI5
    Fatimah ma'am will HEAR this in human voice
    """
    print(f"\n[Jarvis speaks]: {text}")
    
    try:
        # Speak the text using Windows built-in voice
        speaker.Speak(text)
        
        # Small pause after speaking
        time.sleep(0.2)
        
    except Exception as e:
        print(f"[Voice error: {e}]")
        # Still show the message
        print(text)


def record_audio(duration=5, sample_rate=16000):
    """Record audio from microphone using sounddevice"""
    print("[🎤 Listening...]", end=" ", flush=True)
    
    try:
        # Record audio from default microphone
        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype='int16'
        )
        sd.wait()  # Wait for recording to complete
        
        # Save to temporary WAV file
        temp_file = os.path.join(tempfile.gettempdir(), "jarvis_temp.wav")
        wav.write(temp_file, sample_rate, recording)
        
        return temp_file
        
    except Exception as e:
        print(f"\n[Recording error: {e}]")
        return None


def recognize_speech(audio_file):
    """Recognize speech using Google Speech Recognition"""
    if not audio_file or not os.path.exists(audio_file):
        return ""
    
    try:
        recognizer = sr.Recognizer()
        
        with sr.AudioFile(audio_file) as source:
            audio = recognizer.record(source)
        
        # Use Google Speech Recognition (online, but accurate)
        query = recognizer.recognize_google(audio)
        print(f"\n[💬 You said: {query}]")
        
        # Clean up temp file
        try:
            os.remove(audio_file)
        except:
            pass
        
        return query.lower()
        
    except sr.UnknownValueError:
        print("[Could not understand audio]")
        return ""
    except sr.RequestError as e:
        print(f"[Check internet connection: {e}]")
        return ""
    except Exception as e:
        print(f"[Recognition error: {e}]")
        return ""


def get_time():
    """Return current time"""
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    return f"The time is {current_time}"


def get_date():
    """Return current date"""
    current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
    return f"Today is {current_date}"


def tell_joke():
    """Tell a random joke"""
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the developer go broke? Because he used up all his cache!",
        "How many programmers does it take to change a light bulb? None, that's a hardware problem!",
        "Why do Java developers wear glasses? Because they don't C sharp!",
        "What's a computer's favorite snack? Microchips!",
        "Why was the computer cold? It left its Windows open!",
        "What do you call a computer that sings? A Dell!",
        "Why did the PowerPoint presentation cross the road? To get to the other slide!"
    ]
    return random.choice(jokes)


def greet():
    """Return a random greeting"""
    hour = datetime.datetime.now().hour
    
    if 5 <= hour < 12:
        return "Good morning Fatimah ma'am! How can I serve you today?"
    elif 12 <= hour < 17:
        return "Good afternoon Fatimah ma'am! Ready to assist you!"
    elif 17 <= hour < 21:
        return "Good evening Fatimah ma'am! How was your day?"
    else:
        return "Good night Fatimah ma'am! How can I help you?"


def process_command(query):
    """Process the voice command and return appropriate response"""
    query_lower = query.lower().strip()
    
    if not query_lower:
        return ""
    
    # ============ GREETINGS ============
    if any(word in query_lower for word in ["hello", "hi", "hey", "salam", "assalam"]):
        return greet()
    
    if "good morning" in query_lower:
        return "Good morning Fatimah ma'am! Have a wonderful day ahead!"
    
    if "good afternoon" in query_lower:
        return "Good afternoon ma'am! Hope you're having a great day!"
    
    if "good evening" in query_lower:
        return "Good evening Fatimah ma'am! How can I help you?"
    
    if "good night" in query_lower:
        return "Good night Fatimah ma'am! Sleep well and have sweet dreams!"
    
    # ============ HOW ARE YOU ============
    if any(phrase in query_lower for phrase in ["how are you", "how r u", "kaisay ho", "kaise ho", "how're you"]):
        return "I'm perfect Fatimah ma'am, thank you for asking! Always ready to serve you!"
    
    # ============ TIME ============
    if any(word in query_lower for word in ["time", "waqt", "clock", "baja"]):
        return get_time()
    
    # ============ DATE ============
    if any(word in query_lower for word in ["date", "day", "today", "taareekh"]):
        return get_date()
    
    # ============ OPEN APPLICATIONS ============
    if any(phrase in query_lower for phrase in ["open chrome", "chrome kholo", "google chrome"]):
        speak("Yes ma'am, I am now opening Chrome...")
        try:
            subprocess.Popen(["chrome"])
        except:
            webbrowser.open("https://www.google.com")
        return "Task completed ma'am"
    
    if any(phrase in query_lower for phrase in ["open google", "google kholo", "search karna hai"]):
        speak("Yes ma'am, I am now opening Google...")
        webbrowser.open("https://www.google.com")
        return "Task completed ma'am"
    
    if any(phrase in query_lower for phrase in ["open notepad", "notepad kholo", "notepad"]):
        speak("Yes ma'am, I am now opening Notepad...")
        subprocess.Popen(["notepad"])
        return "Task completed ma'am"
    
    if any(phrase in query_lower for phrase in ["open calculator", "calculator kholo", "calc"]):
        speak("Yes ma'am, I am now opening Calculator...")
        subprocess.Popen(["calc"])
        return "Task completed ma'am"
    
    if any(phrase in query_lower for phrase in ["open paint", "paint kholo"]):
        speak("Yes ma'am, I am now opening Paint...")
        subprocess.Popen(["mspaint"])
        return "Task completed ma'am"
    
    if any(phrase in query_lower for phrase in ["open youtube", "youtube kholo"]):
        speak("Yes ma'am, I am now opening YouTube...")
        webbrowser.open("https://www.youtube.com")
        return "Task completed ma'am"
    
    # ============ JOKE ============
    if any(word in query_lower for word in ["joke", "mazaak", "funny", "laugh", "hansa"]):
        return tell_joke()
    
    # ============ WHO ARE YOU ============
    if any(phrase in query_lower for phrase in ["who are you", "what is your name", "tum kaun ho"]):
        return "I am Jarvis, your personal voice assistant Fatimah ma'am. Created to serve only you!"
    
    # ============ THANK YOU ============
    if any(phrase in query_lower for phrase in ["thank you", "thanks", "shukriya"]):
        return "You're welcome Fatimah ma'am! Always happy to help you!"
    
    # ============ EXIT ============
    if any(phrase in query_lower for phrase in ["exit", "band karo", "quit", "stop", "bye", "goodbye", "shut down", "close"]):
        speak("Goodbye Fatimah ma'am! Have a wonderful day! I'll be here when you need me.")
        print("\n[Jarvis shutting down...]")
        sys.exit(0)
    
    # ============ UNKNOWN COMMAND ============
    return "Yes ma'am, handling it right away."


def listen():
    """Listen for voice command using sounddevice + Google Speech Recognition"""
    # Record 5 seconds of audio
    audio_file = record_audio(duration=5, sample_rate=16000)
    
    if not audio_file:
        return ""
    
    # Recognize speech
    query = recognize_speech(audio_file)
    
    return query


def main():
    """Main function to run Jarvis voice assistant"""
    # Wake word variants for flexible detection
    wake_variants = ["jarvis", "jervis", "charvis", "jar wise", "hey jarvis", "jar", "javis"]
    
    # ============ INITIAL GREETING (VOICE) ============
    speak("Jarvis at your service ma'am. How can I help you today?")
    
    print("\n" + "="*50)
    print("  🤖 JARVIS IS NOW LISTENING")
    print("  🎤 Say 'Jarvis' followed by your command")
    print("  💬 Or just speak your command directly")
    print("="*50 + "\n")
    
    # ============ CONTINUOUS LISTENING LOOP ============
    while True:
        try:
            # Listen for voice input
            query = listen()
            
            if not query:
                continue
            
            # Check for wake word
            if any(w in query.lower() for w in wake_variants):
                print("[✅ Wake word detected!]")
                
                # Extract command after wake word
                command = query.lower()
                for variant in sorted(wake_variants, key=len, reverse=True):
                    if variant in command:
                        command = command.replace(variant, "").strip()
                        break
                
                if command:
                    response = process_command(command)
                    if response:
                        speak(response)  # VOICE RESPONSE
                else:
                    speak("Yes ma'am, I am listening. What can I do for you?")
            
            # Also process commands without wake word (direct commands)
            else:
                response = process_command(query)
                if response:
                    speak(response)  # VOICE RESPONSE
                
        except KeyboardInterrupt:
            speak("Goodbye Fatimah ma'am!")
            print("\nJarvis shutting down...")
            break
        except Exception as e:
            print(f"Error: {e}")
            speak("Yes ma'am, handling it right away.")


if __name__ == "__main__":
    main()
