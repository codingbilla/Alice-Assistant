# Alice AI Agent - Configuration File
# Yeh file change karo, system automatically adapt karega

# 🔧 BASIC SETTINGS - Yahi change karo
AGENT_CONFIG = {
    'name': 'Alice',
    'version': '2.2',
    'language': 'Hindi/English',
    'creator': 'Your Name',
    
    # 👤 Personality Settings
    'personality': {
        'mood': 'friendly',
        'response_style': 'helpful',
        'humor_level': 'medium'
    },
    
    # 🧠 Thinking Modes
    'thinking_modes': ['analytical', 'creative', 'practical'],
    
    # 🛡️ Security Settings
    'security': {
        'max_input_length': 500,
        'allowed_characters': r'^[a-zA-Z0-9\s\?\.\!\,\']+$',
        'blocked_patterns': [
            r'<script>', r'drop table', r'delete from',
            r'union select', r'javascript:', r'malicious'
        ]
    },
    
    # 📚 Memory Settings
    'memory': {
        'max_conversations': 10,
        'auto_save': True
    }
}

# 🎯 SKILLS LIST - Naye skills yahan add karo
AVAILABLE_SKILLS = {
    'basic_chat': True,
    'memory_recall': True,
    'file_operations': False,  # Change to True when needed
    'web_search': False,        # Change to True when needed
    'calculations': True
}

# 🌟 RESPONSE TEMPLATES - Yeh easily change kar sako
RESPONSE_TEMPLATES = {
    'greeting': [
        "Hello! I'm {name}. How can I help you today? 😊",
        "Hi there! {name} here. What's on your mind? 🌟",
        "Hey! I'm {name}, ready to assist you! 💫"
    ],
    
    'question': [
        "That's an interesting question about '{query}'!",
        "I'm thinking about your question: '{query}'"
    ]
}

def get_config():
    """Current configuration return karta hai"""
    return AGENT_CONFIG

def update_config(new_settings):
    """Configuration update karta hai"""
    AGENT_CONFIG.update(new_settings)
    print(f"✅ Config updated: {new_settings}")