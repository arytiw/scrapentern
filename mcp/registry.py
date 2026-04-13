from mcp.tools.scraper import search_jobs

_TOOLS = {}

def register_tool(name: str, func):
    """Stores a function in the global tool registry by name."""
    _TOOLS[name] = func

def call_tool(name: str, *args, **kwargs):
    """Executes a registered tool and returns its result. Raises error if not found."""
    if name not in _TOOLS:
        raise KeyError(f"Tool '{name}' not found in registry.")
    return _TOOLS[name](*args, **kwargs)

def list_tools():
    """Returns a list of all registered tool names."""
    return list(_TOOLS.keys())

# Internal Tool Registration
register_tool("job_search", search_jobs)
