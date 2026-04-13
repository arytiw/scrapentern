from typing import TypedDict, List, Dict

class AgentState(TypedDict):
    """
    Represents the full global workflow state for the LangGraph agent.
    
    Fields:
    - run_id: str - Unique identifier for the current execution run.
    - user_goal: str - The specific objective or prompt defined by the user.
    - plan: list[str] - An ordered list of actionable steps to accomplish the goal.
    - current_step: str - The specific step from the plan currently being executed.
    - search_results: list[dict] - Data gathered from external searches or web scraping.
    - evaluations: list[dict] - Analytical assessments of the acquired search results.
    - applications: list[dict] - Records of successful applications (e.g., jobs, forms).
    - memory_notes: list[str] - Contextual notes or insights preserved across different steps.
    - reflection: str - Final thoughts, summaries, or post-run self-analysis.
    - status: str - The current phase of the agent lifecycle:
                    (planning | searching | evaluating | applying | reflecting | done | error)
    - errors: list[str] - A collection of accumulated error messages or failure states.
    """
    run_id: str
    user_goal: str
    location: str
    
    plan: List[str]
    current_step: str
    
    search_results: List[Dict]
    evaluations: List[Dict]
    applications: List[Dict]
    
    memory_notes: List[str]
    reflection: str
    
    status: str
    
    errors: List[str]

def create_initial_state(user_goal: str, location: str, run_id: str) -> AgentState:
    """
    Creates and returns a newly initialized AgentState dictionary.
    """
    return {
        "run_id": run_id,
        "user_goal": user_goal,
        "location": location,
        "plan": [],
        "current_step": "",
        "search_results": [],
        "evaluations": [],
        "applications": [],
        "memory_notes": [],
        "reflection": "",
        "status": "planning",  # Initial status
        "errors": []
    }

def update_status(state: AgentState, status: str) -> AgentState:
    """
    Returns a new copy of the state with the specified status updated.
    Does not mutate the original state.
    """
    new_state = state.copy()
    new_state["status"] = status
    return new_state

def append_error(state: AgentState, error: str) -> AgentState:
    """
    Returns a new copy of the state with the provided error message appended.
    Does not mutate the original state's errors list.
    """
    new_state = state.copy()
    # Shallow copy the inner errors list to prevent mutation of the input state
    new_state["errors"] = list(new_state["errors"])
    new_state["errors"].append(error)
    return new_state
