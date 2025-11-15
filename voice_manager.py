# voice_manager.py - UPDATED WITH SPEECH RECOGNITION
import time
import threading
import pyttsx3
import speech_recognition as sr

class VoiceManager:
    def __init__(self, voice_gender='female', rate=180):
        print("🔊 Voice Manager: Initializing with PyTTSx3...")
        
        try:
            # Text-to-Speech initialization
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', rate)
            
            # Set voice gender
            voices = self.engine.getProperty('voices')
            if voice_gender == 'female' and len(voices) > 1:
                self.engine.setProperty('voice', voices[1].id)
            else:
                self.engine.setProperty('voice', voices[0].id)
            
            # Speech Recognition initialization
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
            
            # Adjust for ambient noise
            print("🎤 Calibrating microphone for ambient noise...")
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
            
            self.is_speaking = False
            self.is_listening = False
            self.voice_enabled = True
            self.speech_recognition_enabled = True
            print("✅ Voice system: PyTTSx3 & SpeechRecognition initialized successfully!")
            
        except Exception as e:
            print(f"❌ Voice system error: {e}")
            print("🔇 Switching to text-only mode...")
            self.voice_enabled = False
            self.speech_recognition_enabled = False
            self.is_speaking = False
            self.is_listening = False
    
    def speak(self, text):
        """Text ko voice mein bolta hai"""
        if not self.voice_enabled:
            print(f"🤖 Alice: {text}")
            return True
            
        try:
            print(f"🤖 Alice: {text}")
            
            # Direct speaking without threading (more reliable)
            self.engine.say(text)
            self.engine.runAndWait()
            
            return True
            
        except Exception as e:
            print(f"❌ Speaking error: {e}")
            return False
    
    def listen(self, timeout=5, phrase_time_limit=10):
        """Microphone se voice input leta hai"""
        if not self.speech_recognition_enabled:
            print("🎤 [Speech recognition disabled - Type your command]")
            return None
        
        try:
            print("🎤 Listening... (Speak now)")
            self.is_listening = True
            
            with self.microphone as source:
                # Listen for audio with timeout
                audio = self.recognizer.listen(
                    source, 
                    timeout=timeout, 
                    phrase_time_limit=phrase_time_limit
                )
            
            print("🔄 Processing speech...")
            self.is_listening = False
            
            # Convert speech to text
            text = self.recognizer.recognize_google(audio)
            print(f"👤 You said: {text}")
            return text.lower()
            
        except sr.WaitTimeoutError:
            print("⏰ Listening timeout - no speech detected")
            self.is_listening = False
            return None
        except sr.UnknownValueError:
            print("🤔 Could not understand audio")
            self.is_listening = False
            return None
        except sr.RequestError as e:
            print(f"❌ Speech recognition error: {e}")
            self.is_listening = False
            return None
        except Exception as e:
            print(f"❌ Listening error: {e}")
            self.is_listening = False
            return None
    
    def continuous_listen(self, callback, stop_phrase="stop listening"):
        """Continuous listening mode"""
        if not self.speech_recognition_enabled:
            print("🎤 Speech recognition not available")
            return
        
        print(f"🎤 Continuous listening activated! Say '{stop_phrase}' to stop.")
        
        while True:
            try:
                command = self.listen(timeout=10, phrase_time_limit=15)
                
                if command:
                    if stop_phrase in command:
                        print("🛑 Continuous listening stopped")
                        break
                    
                    # Process the command
                    callback(command)
                    
            except KeyboardInterrupt:
                print("\n🛑 Listening interrupted")
                break
    
    def speak_async(self, text):
        """Async speaking with threading"""
        if not self.voice_enabled:
            print(f"🤖 Alice: {text}")
            return
            
        def speak_thread():
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception as e:
                print(f"❌ Async speaking error: {e}")
        
        thread = threading.Thread(target=speak_thread)
        thread.daemon = True
        thread.start()
    
    def stop_listening(self):
        """Voice listening stop"""
        self.is_listening = False
        print("🔇 Voice listening stopped")
    
    def get_voice_status(self):
        """Voice status return karta hai"""
        if self.voice_enabled and self.speech_recognition_enabled:
            return "🎤 Voice: FULL (Speech + Output)"
        elif self.voice_enabled:
            return "🔊 Voice: OUTPUT ONLY"
        else:
            return "🔇 Voice: DISABLED"
    
    def is_voice_available(self):
        """Check if voice features available"""
        return self.voice_enabled
    
    def is_speech_recognition_available(self):
        """Check if speech recognition available"""
        return self.speech_recognition_enabled
    
    def stop_speaking(self):
        """Speaking stop karta hai"""
        if self.voice_enabled:
            self.engine.stop()
    
    def test_voice(self):
        """Voice system test karta hai"""
        if not self.voice_enabled:
            return "Voice system not available"
        
        try:
            voices = self.engine.getProperty('voices')
            current_voice = self.engine.getProperty('voice')
            rate = self.engine.getProperty('rate')
            
            test_text = "Hello! This is Alice AI assistant speaking."
            print(f"🔊 Testing voice: {test_text}")
            
            self.engine.say(test_text)
            self.engine.runAndWait()
            
            return f"Voice test successful! Rate: {rate}"
        except Exception as e:
            return f"Voice test failed: {e}"
    
    def test_speech_recognition(self):
        """Speech recognition test karta hai"""
        if not self.speech_recognition_enabled:
            return "Speech recognition not available"
        
        print("🎤 Speech recognition test - Please speak something...")
        result = self.listen(timeout=10)
        
        if result:
            return f"Speech recognition successful! You said: {result}"
        else:
            return "Speech recognition test failed"