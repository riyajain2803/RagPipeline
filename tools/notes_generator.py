"""
Tool 1: Notes Generator
Generates structured notes from user input
"""
from config import get_llm


class NotesGenerator:
    """Generate comprehensive notes from input"""
    
    def __init__(self):
        self.llm = get_llm()
        self.tool_name = "notes_generator"
    
    def generate(self, topic: str) -> str:
        """
        Generate detailed notes on a topic
        
        Args:
            topic: Topic to generate notes for
        
        Returns:
            Generated notes as string
        """
        prompt = f"""You are an expert note-taking assistant. Create well-structured, concise notes for the following topic:

Topic: {topic}

Please provide notes in the following format:
1. Overview
2. Key Points (2-3 bullet points)
3. Important Details
4. Summary

Keep notes clear, organized, and easy to understand."""
        
        # Generate notes using LLM
        notes = self.llm.generate(prompt)
        return notes
    
    def get_tool_info(self):
        """Return tool information"""
        return {
            "name": self.tool_name,
            "description": "Generates structured, comprehensive notes from a given topic or content"
        }


# Create singleton instance
notes_generator = NotesGenerator()
