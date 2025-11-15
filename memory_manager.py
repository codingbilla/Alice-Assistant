# memory_manager.py - Memory Management for Alice
import json
import os

class MemoryManager:
    def __init__(self, memory_file="alice_memory.json"):
        self.memory_file = memory_file
        self.memories = []
        self.conversations = []
        self._load_memory()
    
    def _load_memory(self):
        """Memory file se data load karta hai"""
        try:
            if os.path.exists(self.memory_file):
                with open(self.memory_file, 'r') as f:
                    data = json.load(f)
                    self.memories = data.get('memories', [])
                    self.conversations = data.get('conversations', [])
        except Exception as e:
            print(f"Memory load error: {e}")
            self.memories = []
            self.conversations = []
    
    def _save_memory(self):
        """Memory file mein data save karta hai"""
        try:
            data = {
                'memories': self.memories,
                'conversations': self.conversations
            }
            with open(self.memory_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Memory save error: {e}")
    
    def add_memory(self, memory_text):
        """Naya memory add karta hai"""
        self.memories.append(memory_text)
        self._save_memory()
    
    def add_conversation(self, conversation_text):
        """Conversation history add karta hai"""
        self.conversations.append(conversation_text)
        # Keep only last 50 conversations
        if len(self.conversations) > 50:
            self.conversations = self.conversations[-50:]
        self._save_memory()
    
    def get_memories(self):
        """All memories return karta hai"""
        return self.memories.copy()
    
    def get_conversations(self):
        """Conversation history return karta hai"""
        return self.conversations.copy()
    
    def clear_memories(self):
        """All memories clear karta hai"""
        self.memories = []
        self._save_memory()
    
    def search_memories(self, keyword):
        """Memories mein search karta hai"""
        keyword = keyword.lower()
        return [memory for memory in self.memories if keyword in memory.lower()]