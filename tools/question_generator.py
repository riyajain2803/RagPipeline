"""
Tool 2: Question Generator
Generates relevant questions based on input
"""
from config import get_llm


class QuestionGenerator:
    """Generate questions from content"""
    
    def __init__(self):
        self.llm = get_llm()
        self.tool_name = "question_generator"
    
    def generate(self, content: str, num_questions: int = 5) -> str:
        """
        Generate questions based on content
        
        Args:
            content: Content to generate questions from
            num_questions: Number of questions to generate
        
        Returns:
            Generated questions as string
        """
        prompt = f"""You are an expert question generator. Create {num_questions} thoughtful, relevant questions based on the following content:

Content: {content}

Please generate questions that:
1. Test understanding of key concepts
2. Encourage critical thinking
3. Are clear and well-structured
4. Range from basic to advanced difficulty

Format each question with a number and question mark."""
        
        # Generate questions using LLM
        questions = self.llm.generate(prompt)
        return questions
    
    def get_tool_info(self):
        """Return tool information"""
        return {
            "name": self.tool_name,
            "description": "Generates relevant questions based on provided content or topic"
        }


# Create singleton instance
question_generator = QuestionGenerator()
