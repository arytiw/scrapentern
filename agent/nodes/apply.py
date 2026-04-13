import json
from agent.nodes.base import BaseNode
from agent.state import AgentState, append_error
from llm.gemini_client import get_llm

class ApplyNode(BaseNode):
    def __init__(self):
        super().__init__(name="apply")
        self.llm = get_llm()

    def run(self, state: AgentState) -> AgentState:
        """Generates tailored application materials for top-scored jobs."""
        evaluations = state.get("evaluations", [])
        if not evaluations:
            return append_error(state, "ApplyNode: No evaluations available to proceed with applications.")

        # Filter and sort evaluations to find top 2 scoring jobs
        valid_evals = [e for e in evaluations if isinstance(e, dict) and "score" in e]
        # Ensure scores are numeric for sorting
        for e in valid_evals:
            try:
                e["score"] = float(e["score"])
            except (ValueError, TypeError):
                e["score"] = 0.0
        
        valid_evals.sort(key=lambda x: x.get("score", 0), reverse=True)
        top_targets = valid_evals[:2]
        
        user_goal = state.get("user_goal", "")
        application_results = []
        
        for target in top_targets:
            title = target.get("title", "N/A")
            company = target.get("company", "N/A")
            
            prompt = (
                f"User Goal: {user_goal}\n"
                f"Job Title: {title}\n"
                f"Company: {company}\n\n"
                "Task: Generate a short tailored internship application.\n"
                "Include:\n"
                "- role\n"
                "- company\n"
                "- 3-4 line cover letter\n"
                "Keep it concise. Return ONLY a JSON object with keys: 'role', 'company', 'cover_letter'."
            )
            
            try:
                response = self.llm.generate(prompt).strip()
                
                # Clean markdown
                clean_response = response
                if "```" in response:
                    clean_response = response.split("```")[1]
                    if clean_response.startswith("json"):
                        clean_response = clean_response[4:]
                    clean_response = clean_response.strip()
                
                app_data = json.loads(clean_response)
                application_results.append(app_data)
                
            except Exception:
                # Fallback for individual application generation failure
                application_results.append({
                    "role": title,
                    "company": company,
                    "cover_letter": "Error generating tailored application content."
                })

        # Update state copy
        updated_state = state.copy()
        updated_state["applications"] = application_results
        updated_state["status"] = "applying"
        
        return updated_state
