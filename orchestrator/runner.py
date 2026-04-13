import uuid
from agent.graph import get_graph
from agent.state import create_initial_state

def run_agent(user_goal: str, location: str) -> dict:
    """
    Initializes and executes the agent workflow for a specific goal.
    Returns the final state after all nodes have executed.
    """
    # Unique identifier for the run
    run_id = str(uuid.uuid4())[:8]
    
    # Initialize the workflow state
    state = create_initial_state(user_goal, location, run_id)
    
    # Retrieve the compiled LangGraph workflow
    graph = get_graph()
    
    # Invoke the graph synchronously
    result = graph.invoke(state)
    
    return result
