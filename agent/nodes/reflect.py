from agent.nodes.base import BaseNode
from agent.state import AgentState
from llm.gemini_client import get_llm

class ReflectNode(BaseNode):
    def __init__(self):
        super().__init__(name="reflect")
        self.llm = get_llm()

    def run(self, state: AgentState) -> AgentState:
        """Synthesizes insights and suggests improvements based on the run's outcomes."""
        user_goal = state.get("user_goal", "")
        evaluations = state.get("evaluations", [])
        applications = state.get("applications", [])
        
        prompt = (
            f"User Goal: {user_goal}\n"
            f"Evaluated Jobs: {evaluations}\n"
            f"Generated Applications: {applications}\n\n"
            "Task: Based on the goal, evaluated jobs, and generated applications, "
            "suggest 2-3 specific improvements for better internship success. "
            "Keep it concise and professional."
        )
        
        try:
            response = self.llm.generate(prompt).strip()
        except Exception:
            response = "Reflection step failed due to processing error."

        # Create updated state copy
        updated_state = state.copy()
        updated_state["reflection"] = response
        
        # Add to memory notes immutably
        current_notes = list(updated_state.get("memory_notes", []))
        current_notes.append(response)
        updated_state["memory_notes"] = current_notes
        
        updated_state["status"] = "reflecting"
        
        return updated_state
