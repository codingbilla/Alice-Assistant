# core_functions.py - YEH NAYA FILE BANAO
import datetime
import random

class CoreFunctions:
    def __init__(self):
        self.memory = []
        self.conversation_count = 0
    
    def get_time(self):
        """Current time and date return karta hai"""
        now = datetime.datetime.now()
        return f"🕒 Current time: {now.strftime('%I:%M %p')} | Date: {now.strftime('%d %b %Y')}"
    
    def get_weather(self):
        """Weather information return karta hai"""
        weather_conditions = [
            "☀️  Sunny and clear - Perfect day!",
            "⛅ Partly cloudy - Light jacket might be needed",
            "🌧️  Light rain - Don't forget umbrella!",
            "🌤️  Mostly sunny - Great weather!",
            "💨 Windy - Hold onto your hat!",
            "🌫️  Foggy - Drive carefully!",
            "🌦️  Scattered showers - Carry rain gear"
        ]
        temperatures = random.randint(18, 35)
        return f"🌡️ Weather: {random.choice(weather_conditions)} | Temp: {temperatures}°C"
    
    def calculate(self, expression):
        """Mathematical calculation karta hai"""
        try:
            # Safety check
            allowed_chars = '0123456789+-*/. ()'
            if all(c in allowed_chars for c in expression.replace(' ', '')):
                result = eval(expression)
                return f"🧮 Calculation: {expression} = {result}"
            else:
                return "❌ Invalid calculation expression"
        except Exception as e:
            return f"❌ Calculation error: {str(e)}"
    
    def get_memory_stats(self):
        """Memory statistics return karta hai"""
        return f"💾 Memory: {len(self.memory)} items | Conversations: {self.conversation_count}"
    
    def add_to_memory(self, item):
        """Item memory mein add karta hai"""
        self.memory.append({
            'item': item,
            'timestamp': datetime.datetime.now()
        })
        self.conversation_count += 1
    
    def clear_memory(self):
        """Memory clear karta hai"""
        self.memory.clear()
        return "🧹 Memory cleared successfully!"