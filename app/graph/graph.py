from langgraph.graph import StateGraph
from app.graph.state import RAGState
from app.graph.nodes import rerank_node, generate_node


def build_graph():
    graph = StateGraph(RAGState)

    graph.add_node("rerank", rerank_node)
    graph.add_node("generate", generate_node)

    graph.set_entry_point("rerank")

    graph.add_edge("rerank", "generate")

    return graph.compile()
