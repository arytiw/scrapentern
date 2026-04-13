import json
from orchestrator.runner import run_agent

def main():
    """Main entry point to execute the job search agent."""
    user_goal = "Find backend internships and generate applications"
    
    print("=" * 60)
    print("🚀 SCRAPENTERN AGENT INITIALIZED")
    print(f"🎯 TARGET GOAL: {user_goal}")
    print("=" * 60)
    
    # Execute the agent workflow
    final_state = run_agent(user_goal)
    
    print("\n✅ PROCESS COMPLETED")
    print("-" * 60)
    
    # Display results cleanly
    apps = final_state.get("applications", [])
    if apps:
        print(f"\n📩 GENERATED APPLICATIONS ({len(apps)}):")
        for i, app in enumerate(apps, 1):
            print(f"\n[{i}] COMPANY: {app.get('company')}")
            print(f"    ROLE:    {app.get('role')}")
            print(f"    CONTENT: {app.get('cover_letter', '')[:200]}...")
    else:
        print("\n📭 No applications were generated.")

    print("\n💡 AGENT REFLECTION:")
    print(final_state.get("reflection", "No reflection available."))
    
    if final_state.get("errors"):
        print("\n❌ ERRORS LOGGED:")
        for error in final_state["errors"]:
            print(f"- {error}")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"FATAL: Application failed to start: {e}")
