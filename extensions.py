# Alice AI Agent - Extensions
# Naye features yahan add karo, phir main_system mein enable karo

class AliceExtensions:
    """Extra features - Enable when needed"""
    
    @staticmethod
    def enable_file_operations():
        """File operations enable karta hai"""
        def file_skill(user_input, context):
            if 'read' in user_input.lower():
                return "📁 File reading enabled!"
            return "File operations ready"
        
        return file_skill
    
    @staticmethod
    def enable_voice_features():
        """Voice features enable karta hai"""
        def voice_skill(user_input, context):
            return "🎤 Voice features activated!"
        
        return voice_skill
    
    @staticmethod
    def enable_learning_mode():
        """Learning mode enable karta hai"""
        def learning_skill(user_input, context):
            return "🧠 Learning mode enabled - I'll improve with time!"
    
    @staticmethod
    def add_custom_response_pattern(pattern, response):
        """Custom response pattern add karta hai"""
        def pattern_skill(user_input, context):
            if pattern in user_input.lower():
                return response
            return "Pattern matched!"
        
        return pattern_skill