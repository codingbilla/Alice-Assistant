# commands.py - YEH NAYA FILE BANAO
import random
import datetime

class AliceCommands:
    @staticmethod
    def get_greeting():
        """Random greeting return karta hai"""
        current_hour = datetime.datetime.now().hour
        
        if 5 <= current_hour < 12:
            time_greeting = "Good morning!"
        elif 12 <= current_hour < 17:
            time_greeting = "Good afternoon!"
        elif 17 <= current_hour < 21:
            time_greeting = "Good evening!"
        else:
            time_greeting = "Hello!"
        
        greetings = [
            f"{time_greeting} I'm Alice! 😊",
            f"{time_greeting} How can I help you today? 👋",
            f"Hi there! {time_greeting} I'm ready to assist!",
            f"Namaste! 🙏 {time_greeting}",
            f"Hey! {time_greeting} What's up?",
            f"{time_greeting} Alice here! 🎙️",
            f"Hi! {time_greeting} I'm listening...",
            f"{time_greeting} Ready for voice commands! 🎯"
        ]
        return random.choice(greetings)
    
    @staticmethod
    def get_help():
        """Help menu return karta hai"""
        return """
🤖 **ALICE VOICE ASSISTANT - HELP MENU**

🎤 **VOICE COMMANDS:**
• Say "Alice" - Activate voice mode
• "Time" - Current time batao
• "Weather" - Mausam ka haal
• "Calculate" - Math solve karo
• "Stop listening" - Voice mode band karo
• "Help" - Ye menu dikhao
• "Exit" - Program band karo

⌨️ **TEXT COMMANDS:**
• Type normally - Normal conversation
• "voice mode" - Voice mode switch karo
• "help" - Help menu
• "exit" - Quit

🔧 **FEATURES:**
• Voice Recognition (Bolkar commands do)
• Text-to-Speech (Alice jawab degi)
• Time & Date
• Weather Updates
• Calculator
• Name Recognition
• Memory Management

💡 **EXAMPLES:**
Voice: "Alice, what time is it?"
Text: "Calculate 25 * 4"
Voice: "Alice, how is the weather?"
"""

    @staticmethod
    def recognize_name(user_input):
        """User ke name recognize karta hai"""
        name_keywords = {
            'rj': 'Hello RJ! 😊 How can I assist you today?',
            'rajes': 'Namaste Rajesh bhai! 🙏 Kya help chahiye?',
            'raj': 'Hey Raj! 👋 What can I do for you?',
            'bro': 'Hey bro! 🤙 Tell me what you need!',
            'boss': 'Yes boss! 🫡 Ready for your commands!',
            'bhai': 'Kya haal hai bhai! 😎',
            'dost': 'Hello dost! 🫂 Batao kya kaam hai?'
        }
        
        user_lower = user_input.lower()
        
        for keyword, response in name_keywords.items():
            if keyword in user_lower:
                return response
        
        # Special responses for certain patterns
        if any(word in user_lower for word in ['good', 'awesome', 'great', 'nice']):
            return "Glad to hear that! 😊 How can I help?"
        
        elif any(word in user_lower for word in ['bad', 'sad', 'tired', 'bore']):
            comforting_words = [
                "Don't worry! I'm here to help! 💪",
                "Cheer up! Let me assist you with something! 🌟",
                "I understand. Maybe I can help you with some work? 🛠️",
                "It's okay! Tell me what you need! 🤗"
            ]
            return random.choice(comforting_words)
        
        return None

    @staticmethod
    def get_joke():
        """Random joke return karta hai"""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything! 😄",
            "Why did the scarecrow win an award? He was outstanding in his field! 🌾",
            "Why don't skeletons fight each other? They don't have the guts! 💀",
            "What do you call a fake noodle? An impasta! 🍝",
            "Why did the math book look so sad? Because it had too many problems! 📚",
            "Why don't eggs tell jokes? They'd crack each other up! 🥚",
            "What do you call a bear with no teeth? A gummy bear! 🐻"
        ]
        return random.choice(jokes)

    @staticmethod
    def get_compliment():
        """Random compliment return karta hai"""
        compliments = [
            "You're doing amazing work! 🌟",
            "Your energy is contagious! ⚡",
            "You have a great sense of humor! 😄",
            "You're smarter than you think! 🧠",
            "Your voice commands are crystal clear! 🎙️",
            "You're making great progress with technology! 💻",
            "Your questions are always interesting! 💭"
        ]
        return random.choice(compliments)

    @staticmethod
    def get_fun_fact():
        """Random fun fact return karta hai"""
        fun_facts = [
            "Did you know? Honey never spoils! 🍯",
            "Fun fact: The shortest war in history lasted only 38 minutes! ⏳",
            "Interesting: A day on Venus is longer than a year on Venus! 🌍",
            "Wow: There are more possible iterations of a game of chess than there are atoms in the known universe! ♟️",
            "Amazing: The world's oldest known recipe is for beer! 🍺",
            "Cool fact: Octopuses have three hearts! 🐙"
        ]
        return random.choice(fun_facts)

    @staticmethod
    def process_special_commands(user_input):
        """Special commands process karta hai"""
        user_lower = user_input.lower()
        
        # Joke command
        if any(word in user_lower for word in ['joke', 'funny', 'hasya', 'majak']):
            return AliceCommands.get_joke()
        
        # Compliment command
        elif any(word in user_lower for word in ['compliment', 'praise', 'tarif']):
            return AliceCommands.get_compliment()
        
        # Fun fact command
        elif any(word in user_lower for word in ['fact', 'interesting', 'rochak']):
            return AliceCommands.get_fun_fact()
        
        # Thank you response
        elif any(word in user_lower for word in ['thanks', 'thank you', 'dhanyavad', 'shukriya']):
            return "You're welcome! 😊 Is there anything else I can help with?"
        
        # How are you
        elif any(word in user_lower for word in ['how are you', 'kaise ho', 'kya haal']):
            return "I'm doing great! Ready to help you with voice and text commands! 🎙️"
        
        return None