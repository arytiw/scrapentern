import json
from agent.nodes.base import BaseNode
from agent.state import AgentState, append_error
from llm.gemini_client import get_llm

class EvaluateNode(BaseNode):
    def __init__(self):
        super().__init__(name="evaluate")
        self.llm = get_llm()

    def run(self, state: AgentState) -> AgentState:
        """Evaluates search results against the user goal using LLM scoring."""
        search_results = state.get("search_results", [])
        if not search_results:
            return append_error(state, "EvaluateNode: No search results available for evaluation.")

        user_goal = state.get("user_goal", "")
        # Limit context size by taking top 5 listings
        top_listings = search_results[:5]
        
        prompt = (
            f"User Goal: {user_goal}\n\n"
            f"Job Listings:\n{json.dumps(top_listings, indent=2)}\n\n"
            "Task: Score each job from 1-10 based on relevance to the user goal. "
            "Return ONLY a JSON list of objects with keys: 'title', 'company', 'score', 'reason'."
        )
        
        try:
            response = self.llm.generate(prompt).strip()
            
            # Clean markdown formatting if present
            clean_response = response
            if "```" in response:
                parts = response.split("```")
                clean_response = parts[1]
                if clean_response.startswith("json"):
                    clean_response = clean_response[4:]
                clean_response = clean_response.strip()

            try:
                evaluations = json.loads(clean_response)
                if not isinstance(evaluations, list):
                    evaluations = [evaluations]
            except Exception:
                # Fallback storage for unparseable but present response
                evaluations = [{"raw_response": response, "error": "JSON parse failed"}]
                
        except Exception as e:
            return append_error(state, f"EvaluateNode LLM call failed: {str(e)}")

        # Create updated state copy
        updated_state = state.copy()
        updated_state["evaluations"] = evaluations
        updated_state["status"] = "evaluating"
        
        return updated_state
