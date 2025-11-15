# main_system.py - UPDATED WITH VOICE INPUT
import os
import sys
import time
from datetime import datetime

# Add current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from voice_manager import VoiceManager
from ai_brain import AIBrain
from memory_manager import MemoryManager

class AliceSystem:
    def __init__(self):
        print("🚀 Starting Alice AI System...")
        
        # Initialize components
        try:
            self.voice_manager = VoiceManager()
            self.memory_manager = MemoryManager()
            self.ai_brain = AIBrain(self.memory_manager)
            
            print("✅ Alice AI System initialized successfully!")
            
        except Exception as e:
            print(f"❌ System initialization error: {e}")
            print("🔇 Running in basic mode...")
            self.voice_manager = None
            self.memory_manager = MemoryManager()
            self.ai_brain = AIBrain(self.memory_manager)
    
    def get_system_status(self):
        """System status display karta hai"""
        current_time = datetime.now().strftime("%I:%M %p")
        current_date = datetime.now().strftime("%d %b %Y")
        
        # Weather simulation
        weather_conditions = ["☀️ Sunny", "🌧️ Rainy", "☁️ Cloudy", "💨 Windy"]
        import random
        weather = random.choice(weather_conditions)
        temp = random.randint(18, 32)
        
        voice_status = self.voice_manager.get_voice_status() if self.voice_manager else "🔇 Voice: DISABLED"
        
        status = f"""
🤖 Alice AI Agent - System Ready!
==================================================
🕒 Current time: {current_time} | Date: {current_date}
🌡️ Weather: {weather} | Temp: {temp}°C
💾 Memory: {len(self.memory_manager.memories)} items 
💬 Conversations: {len(self.memory_manager.conversations)}
{voice_status}
==================================================
"""
        return status
    
    def voice_command_callback(self, command):
        """Voice commands process karta hai"""
        print(f"🎤 Voice command received: {command}")
        self.process_command(command)
    
    def start_voice_listening(self):
        """Voice listening mode start karta hai"""
        if not self.voice_manager or not self.voice_manager.is_speech_recognition_available():
            print("❌ Voice listening not available")
            return
        
        print("\n🎤 **VOICE LISTENING MODE ACTIVATED!**")
        print("• Speak your commands naturally")
        print("• Say 'stop listening' to exit voice mode")
        print("• Or press Ctrl+C to interrupt")
        print()
        
        self.voice_manager.continuous_listen(
            callback=self.voice_command_callback,
            stop_phrase="stop listening"
        )
    
    def process_command(self, command):
        """User command process karta hai"""
        if not command or command.lower() in ['exit', 'quit', 'bye']:
            return False
        
        # Special commands
        command_lower = command.lower()
        
        if command_lower == 'voice test':
            if self.voice_manager:
                result = self.voice_manager.test_voice()
                print(f"🔊 {result}")
            else:
                print("❌ Voice manager not available")
            return True
        
        elif command_lower == 'speech test':
            if self.voice_manager:
                result = self.voice_manager.test_speech_recognition()
                print(f"🎤 {result}")
            else:
                print("❌ Voice manager not available")
            return True
        
        elif command_lower == 'listen' or command_lower == 'voice mode':
            self.start_voice_listening()
            return True
        
        # AI brain se response generate karo
        response = self.ai_brain.generate_response(command)
        
        # Voice output agar available hai
        if self.voice_manager and self.voice_manager.is_voice_available():
            self.voice_manager.speak(response)
        else:
            print(f"🤖 Alice: {response}")
        
        return True
    
    def run(self):
        """Main system loop"""
        print(self.get_system_status())
        
        print("\n💬 **COMMAND OPTIONS:**")
        print("📝 **Text Mode:** Type commands normally")
        print("🎤 **Voice Mode:** Type 'listen' or 'voice mode'")
        print("🔊 **Voice Test:** Type 'voice test'")
        print("🎤 **Speech Test:** Type 'speech test'")
        print("🚪 **Exit:** Type 'exit' or 'quit'")
        print()
        
        while True:
            try:
                user_input = input("👤 You: ").strip()
                
                if not self.process_command(user_input):
                    if self.voice_manager and self.voice_manager.is_voice_available():
                        self.voice_manager.speak("Goodbye! Take care!")
                    print("👋 Goodbye!")
                    break
                    
            except KeyboardInterrupt:
                print("\n👋 System interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

if __name__ == "__main__":
    alice = AliceSystem()
    alice.run()