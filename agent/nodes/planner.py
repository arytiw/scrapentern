import json
from agent.nodes.base import BaseNode
from agent.state import AgentState
from llm.gemini_client import get_llm

class PlannerNode(BaseNode):
    def __init__(self):
        super().__init__(name="planner")
        self.llm = get_llm()

    def run(self, state: AgentState) -> AgentState:
        """Converts the user goal into a list of actionable steps."""
        user_goal = state.get("user_goal", "")
        prompt = (
            f"Convert the following goal into a concrete plan: '{user_goal}'. "
            "Return ONLY a JSON array of strings representing the steps. No explanation."
        )
        
        response = self.llm.generate(prompt).strip()
        
        # Clean potential markdown formatting
        clean_response = response
        if "```" in response:
            clean_response = response.split("```")[1]
            if clean_response.startswith("json"):
                clean_response = clean_response[4:]
            clean_response = clean_response.strip()

        try:
            steps = json.loads(clean_response)
            if not isinstance(steps, list):
                steps = [str(steps)]
        except Exception:
            # Fallback for non-JSON responses
            steps = [s.strip("- ").strip() for s in response.split("\n") if s.strip()]

        new_state = state.copy()
        new_state["plan"] = steps
        new_state["current_step"] = steps[0] if steps else ""
        new_state["status"] = "planning"
        
        return new_state
