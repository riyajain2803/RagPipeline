"""
Main Entry Point - CLI Interface for Agent
"""
import sys
from dotenv import load_dotenv

load_dotenv()


def run_cli():
    """Run Command Line Interface"""
    print("=" * 60)
    print("LangChain Reactive Agent - CLI Mode")
    print("=" * 60)
    print("\nAvailable commands:")
    print("1. Type your query and press Enter")
    print("2. Type 'history' to see interaction history")
    print("3. Type 'tools' to see available tools")
    print("4. Type 'exit' to quit\n")
    
    from controller import agent_controller
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == "exit":
                print("Goodbye!")
                break
            
            elif user_input.lower() == "history":
                history = agent_controller.get_all_history()
                print("\n" + "=" * 60)
                print("Interaction History:")
                print("=" * 60)
                if history and history.get("ids"):
                    for i, interaction_id in enumerate(history["ids"], 1):
                        metadata = history["metadatas"][i-1] if history.get("metadatas") else {}
                        print(f"\n{i}. Query: {metadata.get('query', 'N/A')}")
                        print(f"   Tool: {metadata.get('tool_used', 'N/A')}")
                else:
                    print("No history available")
            
            elif user_input.lower() == "tools":
                tools = agent_controller.get_available_tools()
                print("\n" + "=" * 60)
                print("Available Tools:")
                print("=" * 60)
                for tool_name, tool_info in tools.items():
                    print(f"\n- {tool_info['name']}")
                    print(f"  {tool_info['description']}")
            
            else:
                # Process query
                print("\n" + "=" * 60)
                result = agent_controller.process_query(user_input)
                print("=" * 60)
                
                if result.get("success"):
                    print(f"\n[Tool Used: {result['tool_used']}]")
                    print(f"[Reasoning: {result['tool_reasoning']}]")
                    print(f"\n{result['output']}")
                else:
                    print(f"\nError: {result.get('error', 'Unknown error')}")
        
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {str(e)}")


if __name__ == "__main__":
    run_cli()
