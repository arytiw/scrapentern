from agent.nodes.base import BaseNode
from agent.state import AgentState, append_error
from mcp.registry import call_tool

class SearchNode(BaseNode):
    def __init__(self):
        super().__init__(name="search")

    def run(self, state: AgentState) -> AgentState:
        """Executes job search tool based on the user goal and location."""
        role = state.get("user_goal", "")
        location = state.get("location", "")
        
        try:
            results = call_tool("job_search", role, location)
        except Exception as e:
            # Handle tool call failures
            state = append_error(state, f"SearchNode execution failed: {str(e)}")
            results = []

        # Create updated state copy
        updated_state = state.copy()
        updated_state["search_results"] = results
        updated_state["status"] = "searching"
        
        if not results:
            updated_state = append_error(updated_state, f"No results found for query: '{query}'")
            
        return updated_state
