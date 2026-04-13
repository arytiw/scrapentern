from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from orchestrator.runner import run_agent

class AgentRequest(BaseModel):
    """Schema for agent execution requests."""
    user_goal: str
    location: str

app = FastAPI(
    title="Scrapentern AI Agent API",
    description="API to run the job search and application generation agent."
)

@app.post("/run-agent")
def execute_agent(request: AgentRequest):
    """
    Triggers the LangGraph agent for the provided user goal.
    Returns the complete final state of the agent run.
    """
    try:
        # invoke the orchestrator runner
        result = run_agent(request.user_goal, request.location)
        return result
    except Exception as e:
        # Basic error response format
        return {
            "status": "error",
            "message": f"Agent execution failed: {str(e)}"
        }

if __name__ == "__main__":
    import uvicorn
    # Allow running directly for development
    uvicorn.run(app, host="0.0.0.0", port=8000)
