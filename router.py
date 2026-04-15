"""
Tool Router - Decides which tool to use based on user query
"""
from config import get_llm
import json


class ToolRouter:
    """Routes user queries to appropriate tools"""
    
    def __init__(self):
        self.llm = get_llm()
        self.available_tools = {
            "notes_generator": "Use when user wants to generate structured notes or summaries",
            "question_generator": "Use when user wants to generate questions or test their knowledge"
        }
    
    def decide_tool(self, user_query: str) -> dict:
        """
        Analyze query and decide which tool to use
        
        Args:
            user_query: User's input query
        
        Returns:
            Dictionary with tool name and reasoning
        """
        tools_str = "\n".join([f"- {k}: {v}" for k, v in self.available_tools.items()])
        
        prompt = f"""You are an intelligent agent that routes queries to appropriate tools.

Available tools:
{tools_str}

User Query: {user_query}

Analyze the query and decide which tool is most appropriate.
Respond in JSON format with the following structure:
{{
    "tool": "tool_name",
    "reasoning": "brief explanation of why this tool was chosen",
    "parameters": {{
        "main_input": "the primary input for the selected tool"
    }}
}}

Only respond with valid JSON, no other text."""
        
        response_text = self.llm.generate(prompt)
        
        try:
            # Try to extract JSON from response
            import re
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                decision = json.loads(json_match.group())
            else:
                decision = json.loads(response_text)
        except json.JSONDecodeError:
            # Default to notes generator if parsing fails
            decision = {
                "tool": "notes_generator",
                "reasoning": "Default tool selected due to parsing error",
                "parameters": {"main_input": user_query}
            }
        
        return decision
    
    def get_available_tools(self):
        """Return list of available tools"""
        return self.available_tools


# Create singleton instance
tool_router = ToolRouter()
