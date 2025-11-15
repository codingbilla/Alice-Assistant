# Alice AI Agent - Skills Manager
# NAYE SKILLS YAHI ADD KARO

from core_functions import CoreFunctions
from config import AGENT_CONFIG, AVAILABLE_SKILLS

class SkillsManager:
    """Skills manage karta hai - Naye skills yahi add karo"""
    
    def __init__(self):
        self.core = CoreFunctions()
        self.loaded_skills = {}
        self._load_basic_skills()
    
    def _load_basic_skills(self):
        """Basic skills load karta hai"""
        self.loaded_skills = {
            'chat': self._skill_chat,
            'memory': self._skill_memory,
            'calculate': self._skill_calculate
        }
    
    # 🔧 EXISTING SKILLS - Yeh change kar sako
    def _skill_chat(self, user_input, context=None):
        """Basic chat skill"""
        return f"I understand you said: '{user_input}'. How can I help?"
    
    def _skill_memory(self, user_input, context=None):
        """Memory recall skill"""
        return "I can remember our conversations!"
    
    def _skill_calculate(self, user_input, context=None):
        """Calculation skill"""
        if 'plus' in user_input or '+' in user_input:
            return "I can help with calculations!"
        return "For calculations, use words like 'plus', 'minus'"
    
    # 🎯 NEW SKILLS ADD KARNE KA METHOD
    def add_skill(self, skill_name, skill_function):
        """Naya skill add karta hai"""
        self.loaded_skills[skill_name] = skill_function
        print(f"✅ New skill added: {skill_name}")
    
    def remove_skill(self, skill_name):
        """Skill remove karta hai"""
        if skill_name in self.loaded_skills:
            del self.loaded_skills[skill_name]
            print(f"✅ Skill removed: {skill_name}")
    
    def list_skills(self):
        """Available skills list karta hai"""
        return list(self.loaded_skills.keys())
    
    def execute_skill(self, skill_name, user_input, context=None):
        """Skill execute karta hai"""
        if skill_name in self.loaded_skills:
            return self.loaded_skills[skill_name](user_input, context)
        else:
            return f"Skill '{skill_name}' not available"
    
    # 🆕 PRE-DEFINED NEW SKILLS - Inhe enable kar sako
    
    def _skill_file_operations(self, user_input, context=None):
        """File operations skill - Enable when needed"""
        if 'read file' in user_input.lower():
            return "I can read files!"
        return "File operations available"
    
    def _skill_web_search(self, user_input, context=None):
        """Web search skill - Enable when needed"""
        return "Web search functionality ready"
    
    def enable_advanced_skills(self):
        """Advanced skills enable karta hai"""
        self.add_skill('file_ops', self._skill_file_operations)
        self.add_skill('web_search', self._skill_web_search)
        print("🚀 Advanced skills enabled!")

# 🔧 SKILLS EXTENSION CLASS - Naye features yahan add karo
class AdvancedSkills(SkillsManager):
    """Naye skills is class mein add karo"""
    
    def __init__(self):
        super().__init__()
        self.advanced_features = {}
    
    def add_advanced_feature(self, feature_name, feature_function):
        """Naya advanced feature add karo"""
        self.advanced_features[feature_name] = feature_function
        print(f"🚀 Advanced feature added: {feature_name}")
    
    # 🆕 EXAMPLE ADVANCED FEATURES
    
    def _feature_sentiment_analysis(self, text):
        """Sentiment analysis feature"""
        positive_words = ['good', 'great', 'happy', 'awesome']
        negative_words = ['bad', 'sad', 'angry', 'hate']
        
        if any(word in text.lower() for word in positive_words):
            return "You seem positive! 😊"
        elif any(word in text.lower() for word in negative_words):
            return "I sense some negativity. Can I help? 🤗"
        return "Neutral sentiment detected"
    
    def enable_sentiment_analysis(self):
        """Sentiment analysis enable karta hai"""
        self.add_skill('sentiment', self._feature_sentiment_analysis)