from langgraph.graph import StateGraph
from agent.state import AgentState
from agent.nodes.planner import PlannerNode
from agent.nodes.search import SearchNode
from agent.nodes.evaluate import EvaluateNode
from agent.nodes.apply import ApplyNode
from agent.nodes.reflect import ReflectNode

# Instantiate Nodes
planner = PlannerNode()
search = SearchNode()
evaluate = EvaluateNode()
apply = ApplyNode()
reflect = ReflectNode()

# Initialize Graph
builder = StateGraph(AgentState)

# Add Nodes
builder.add_node("planner", planner.execute)
builder.add_node("search", search.execute)
builder.add_node("evaluate", evaluate.execute)
builder.add_node("apply", apply.execute)
builder.add_node("reflect", reflect.execute)

# Define Sequential Execution Flow
builder.add_edge("planner", "search")
builder.add_edge("search", "evaluate")
builder.add_edge("evaluate", "apply")
builder.add_edge("apply", "reflect")

# Set Entry and Exit points
builder.set_entry_point("planner")
builder.set_finish_point("reflect")

# Compile Graph
graph = builder.compile()

def get_graph():
    """Returns the compiled LangGraph workflow."""
    return graph
