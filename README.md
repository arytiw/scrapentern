# 🚀 Scrapentern: Autonomous Job Search Agent

Scrapentern (Scrape + Intern) is a production-ready AI agent designed to automate the process of finding backend internships and generating tailored applications. Built with **LangGraph** and powered by **Google Gemini**, it follows a sophisticated cognitive loop to handle complex job search tasks autonomously.

---

## 🧠 How it Works

The agent operates through a multi-node workflow orchestrated by LangGraph:

1.  **Planner**: Dissects the user goal ("Find backend internships") into actionable search steps.
2.  **Search**: Executes web searches and scrapes job postings using specialized tools.
3.  **Evaluate**: Analyzes job descriptions against the desired profile to filter for relevance and compatibility.
4.  **Apply**: Generates professional, tailored cover letters and application materials for the selected roles.
5.  **Reflect**: Reviews the entire process, logs errors, and provides a final summary of actions taken.

---

## 🛠️ Project Structure

-   `agent/`: Core agent logic, state definitions, and the LangGraph workflow.
-   `orchestrator/`: The runner that initializes and executes the agent graph.
-   `mcp/`: Tool registry and definitions using the Model Context Protocol.
-   `llm/`: Adapters for LLM communication (optimized for Gemini).
-   `memory/`: Simple state persistence for agent runs.
-   `api.py`: FastAPI implementation for remote agent execution.
-   `main.py`: CLI-based entry point for local development.

---

## 🚀 Getting Started

### 1. Prerequisites
- **Python 3.10+**
- **Google Gemini API Key**: 

### 2. Setup
Clone the repository and set up a virtual environment:

```powershell
# Clone the repository
git clone <repository-url>
cd scrapentern

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies
```powershell
pip install langgraph fastapi uvicorn pydantic google-generativeai python-dotenv
```

### 4. Configuration
Copy the example environment file and add your API key:
```powershell
cp .env.example .env
```
Edit `.env` and set:
`GEMINI_API_KEY=your_actual_key_here`

---

## 🏃 Running the Agent

### CLI Mode (Recommended for testing)
Run the agent directly from the terminal to see the live orchestration steps:
```powershell
python main.py
```

### API Mode
Start the FastAPI server to expose the agent via REST endpoints:
```powershell
python api.py
```
- **Endpoint**: `POST http://localhost:8000/run-agent`
- **Payload**: `{"user_goal": "Find high-growth startup backend internships"}`

---

## 🔒 Security & Privacy
- **Local Logs**: All agent reflections and errors are stored locally.
- **Controlled Tools**: File system operations are scoped to relevant directories to prevent accidental leaks.

## 📜 License
MIT License. Created for educational and personal productivity use.
