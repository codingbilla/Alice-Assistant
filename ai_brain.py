# ai_brain.py - AI Brain for Alice
import random
import re
from datetime import datetime

class AIBrain:
    def __init__(self, memory_manager):
        self.memory_manager = memory_manager
        self.responses = {
            'greetings': [
                "Hello! How can I assist you today?",
                "Hi there! What can I do for you?",
                "Hey! Nice to see you. How can I help?",
                "Greetings! I'm Alice, your AI assistant."
            ],
            'farewells': [
                "Goodbye! Have a great day!",
                "See you later! Take care!",
                "Bye! Come back anytime!",
                "Farewell! It was nice talking to you!"
            ],
            'thanks': [
                "You're welcome!",
                "Happy to help!",
                "Anytime!",
                "Glad I could assist you!"
            ],
            'jokes': [
                "Why don't scientists trust atoms? Because they make up everything!",
                "Why did the scarecrow win an award? He was outstanding in his field!",
                "Why don't eggs tell jokes? They'd crack each other up!",
                "What do you call a fake noodle? An impasta!"
            ]
        }
    
    def generate_response(self, user_input):
        """User input ke basis pe response generate karta hai"""
        input_lower = user_input.lower()
        
        # Greetings
        if any(word in input_lower for word in ['hello', 'hi', 'hey', 'namaste']):
            return random.choice(self.responses['greetings'])
        
        # Time inquiry
        elif 'time' in input_lower:
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}"
        
        # Date inquiry
        elif 'date' in input_lower:
            current_date = datetime.now().strftime("%B %d, %Y")
            return f"Today's date is {current_date}"
        
        # Calculator
        elif any(op in input_lower for op in ['+', '-', '*', '/', 'calculate', 'add', 'subtract', 'multiply']):
            return self._calculate_expression(user_input)
        
        # Jokes
        elif any(word in input_lower for word in ['joke', 'funny', 'laugh']):
            return random.choice(self.responses['jokes'])
        
        # Weather
        elif 'weather' in input_lower:
            weather_conditions = ["☀️ sunny", "🌧️ rainy", "☁️ cloudy", "💨 windy"]
            temp = random.randint(18, 32)
            return f"The weather is {random.choice(weather_conditions)} with a temperature of {temp}°C"
        
        # Memory operations
        elif 'remember' in input_lower:
            return self._handle_memory_operation(user_input)
        
        # Help
        elif 'help' in input_lower:
            return self._show_help()
        
        # Farewells
        elif any(word in input_lower for word in ['bye', 'goodbye', 'exit', 'quit']):
            return random.choice(self.responses['farewells'])
        
        # Thanks
        elif any(word in input_lower for word in ['thank', 'thanks']):
            return random.choice(self.responses['thanks'])
        
        # Default response
        else:
            return self._get_default_response(user_input)
    
    def _calculate_expression(self, text):
        """Simple calculation karta hai"""
        try:
            # Extract numbers and operators
            numbers = re.findall(r'\d+', text)
            if len(numbers) >= 2:
                num1, num2 = int(numbers[0]), int(numbers[1])
                
                if '+' in text or 'add' in text:
                    result = num1 + num2
                    return f"{num1} + {num2} = {result}"
                elif '-' in text or 'subtract' in text:
                    result = num1 - num2
                    return f"{num1} - {num2} = {result}"
                elif '*' in text or 'multiply' in text:
                    result = num1 * num2
                    return f"{num1} × {num2} = {result}"
                elif '/' in text or 'divide' in text:
                    if num2 != 0:
                        result = num1 / num2
                        return f"{num1} ÷ {num2} = {result:.2f}"
                    else:
                        return "I can't divide by zero!"
                else:
                    return f"I found numbers {num1} and {num2}, but what operation? (+, -, *, /)"
            else:
                return "Please provide numbers to calculate!"
                
        except Exception as e:
            return f"Calculation error: {e}"
    
    def _handle_memory_operation(self, text):
        """Memory operations handle karta hai"""
        try:
            if 'show' in text or 'list' in text:
                memories = self.memory_manager.get_memories()
                if memories:
                    return "Your memories:\n- " + "\n- ".join(memories)
                else:
                    return "No memories stored yet!"
            
            elif 'clear' in text or 'delete' in text:
                self.memory_manager.clear_memories()
                return "All memories cleared!"
            
            else:
                # Extract memory content after "remember"
                memory_content = text.split('remember', 1)[1].strip()
                if memory_content:
                    self.memory_manager.add_memory(memory_content)
                    return f"I'll remember: '{memory_content}'"
                else:
                    return "What would you like me to remember?"
                    
        except Exception as e:
            return f"Memory operation failed: {e}"
    
    def _show_help(self):
        """Help information show karta hai"""
        return """
🤖 **Alice AI Assistant - Help Menu**
================================
**Basic Commands:**
- hello/hi/hey - Greeting
- time/date - Current time and date
- joke - Tell a joke
- weather - Weather information
- calculate X + Y - Basic calculations
- remember something - Store memories
- show memories - View stored memories
- help - Show this menu
- exit/quit - Exit the system

**Voice Features:**
- Text-to-speech output available
- Type commands to interact
================================
"""
    
    def _get_default_response(self, user_input):
        """Default responses for unknown inputs"""
        default_responses = [
            "That's interesting! Tell me more.",
            "I understand. How can I help you with that?",
            "Thanks for sharing! Is there anything specific you'd like to know?",
            "I see. What would you like to do next?",
            f"You said: '{user_input}'. Could you elaborate?",
            "I'm learning from our conversation. What else would you like to talk about?"
        ]
        
        # Store conversation
        self.memory_manager.add_conversation(f"User: {user_input}")
        
        return random.choice(default_responses)