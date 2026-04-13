from abc import ABC, abstractmethod
from agent.state import AgentState, update_status, append_error

class BaseNode(ABC):
    """Abstract base class for all agent nodes."""
    
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def run(self, state: AgentState) -> AgentState:
        """Core node logic to be implemented by subclasses."""
        pass

    def execute(self, state: AgentState) -> AgentState:
        """Wrapper to handle exceptions and update state status."""
        try:
            return self.run(state)
        except Exception as e:
            updated_state = append_error(state, f"Node {self.name} failed: {str(e)}")
            updated_state = update_status(updated_state, "error")
            return updated_state
