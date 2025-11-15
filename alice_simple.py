# alice_simple.py - YEH NAYI FILE BANAO
import datetime
import random

class SimpleAlice:
    def __init__(self):
        print("🤖 Alice AI - Simple Version Started!")
        print("Type 'help' for commands\n")
    
    def get_time(self):
        now = datetime.datetime.now()
        return f"🕒 Current time: {now.strftime('%I:%M %p')} | Date: {now.strftime('%d %b %Y')}"
    
    def calculate(self, expression):
        try:
            # Safety check - only basic math
            allowed_chars = '0123456789+-*/. ()'
            if all(c in allowed_chars for c in expression):
                result = eval(expression)
                return f"🧮 Calculation: {expression} = {result}"
            else:
                return "❌ Invalid calculation expression"
        except:
            return "❌ Calculation error"
    
    def process_command(self, user_input):
        user_lower = user_input.lower()
        
        # Greetings
        if any(word in user_lower for word in ['hello', 'hi', 'hey']):
            greetings = ["Hello! 👋", "Hi there! 😊", "Hey! Ready to help!"] 
            return random.choice(greetings)
        
        # Time
        elif 'time' in user_lower:
            return self.get_time()
        
        # Calculate
        elif any(word in user_lower for word in ['calculate', 'compute']):
            expr = user_input.replace('calculate', '').replace('compute', '').strip()
            return self.calculate(expr)
        
        # Help
        elif 'help' in user_lower:
            return """
📖 **ALICE COMMANDS:**
• hello/hi - Greeting
• time - Current time  
• calculate [expression] - Math calculation
• exit - Quit program"""
        
        else:
            return f"I understood: '{user_input}'. How can I assist?"
    
    def start(self):
        print("🤖 Alice: Hello! I'm Alice. Type your commands!")
        
        while True:
            user_input = input("\n👤 You: ").strip()
            
            if user_input.lower() in ['exit', 'quit']:
                print("🤖 Alice: Goodbye! 👋")
                break
            
            response = self.process_command(user_input)
            print(f"🤖 Alice: {response}")

# Run the simple version
if __name__ == "__main__":
    alice = SimpleAlice()
    alice.start()