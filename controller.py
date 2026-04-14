"""
Agent Controller - Handles request logic and tool execution
"""
from router import tool_router
from tools.notes_generator import notes_generator
from tools.question_generator import question_generator
from vector_db import vector_db
import json

class AgentController:
    """Main controller for agent operations"""
    
    def __init__(self):
        self.tools = {
            "notes_generator": notes_generator,
            "question_generator": question_generator
        }
    
    def process_query(self, user_query: str) -> dict:
        """
        Process user query with reasoning and tool selection
        
        Args:
            user_query: User's input query
        
        Returns:
            Response dictionary with output and metadata
        """
        try:
            # Step 1: Route query to appropriate tool
            routing_decision = tool_router.decide_tool(user_query)
            tool_name = routing_decision.get("tool", "notes_generator")
            reasoning = routing_decision.get("reasoning", "")
            parameters = routing_decision.get("parameters", {})
            
            # Step 2: Execute selected tool
            selected_tool = self.tools.get(tool_name)
            if not selected_tool:
                return {
                    "success": False,
                    "error": f"Tool '{tool_name}' not found",
                    "tool_used": None
                }
            
            # Get main input
            main_input = parameters.get("main_input", user_query)
            
            # Execute tool
            if tool_name == "notes_generator":
                output = selected_tool.generate(main_input)
            elif tool_name == "question_generator":
                output = selected_tool.generate(main_input)
            else:
                output = "Tool execution failed"
            
            # Step 3: Store in vector DB
            interaction_id = vector_db.store_interaction(
                query=user_query,
                response=output,
                tool_used=tool_name
            )
            
            # Step 4: Build response
            response = {
                "success": True,
                "user_query": user_query,
                "tool_used": tool_name,
                "tool_reasoning": reasoning,
                "output": output,
                "interaction_id": interaction_id,
                "metadata": {
                    "tool_info": selected_tool.get_tool_info()
                }
            }
            
            return response
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "user_query": user_query
            }
    
    def get_similar_interactions(self, query: str):
        """Retrieve similar past interactions"""
        similar = vector_db.retrieve_similar(query, n_results=3)
        return similar
    
    def get_all_history(self):
        """Get all interaction history"""
        all_data = vector_db.get_all_interactions()
        return all_data
    
    def get_available_tools(self):
        """Return available tools info"""
        return {
            tool_name: tool.get_tool_info() 
            for tool_name, tool in self.tools.items()
        }


# Create singleton instance
agent_controller = AgentController()
