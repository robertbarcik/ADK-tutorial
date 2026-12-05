"""The help desk of the challenge as an MCP server, for looking around with your coding assistant.

    python world_server.py                                        # speaks MCP over stdio
    claude mcp add helpdesk -- python /full/path/to/world_server.py     # for example, in Claude Code

It serves the same eighteen tools as world.py, on one copy of the world that lives as long as the server runs,
plus `reset_world` to start again and `what_changed` to see what your assistant did.

The scorer does not use this server. It hands your build_agent() the tools as plain functions, a fresh world
for every request. This file is for getting to know the systems.
"""
from world import RULES, World

try:                                                  # mcp 1.x
    from mcp.server.fastmcp import FastMCP as Server
except ImportError:                                   # mcp 2.x
    from mcp.server import MCPServer as Server

server = Server("hanatek-helpdesk", instructions=RULES)
world = World()


def _forward(name):
    """A tool that always talks to the current world, also after a reset."""
    template = getattr(World, name)

    def tool(**kwargs):
        return world.tools(only=[name])[0](**kwargs)

    tool.__name__, tool.__doc__ = name, template.__doc__
    tool.__annotations__ = {k: v for k, v in template.__annotations__.items()}
    import inspect
    params = [p for p in inspect.signature(template).parameters.values() if p.name != "self"]
    tool.__signature__ = inspect.Signature(params, return_annotation=dict)
    return tool


for tool_name in World.TOOL_NAMES:
    server.add_tool(_forward(tool_name))


def reset_world() -> dict:
    """Start again with a fresh copy of the help desk. Everything changed so far is forgotten."""
    global world
    world = World()
    return {"reset": True}


def what_changed() -> dict:
    """What differs from the fresh help desk, and which tools were called so far."""
    return {"changes": [list(c) for c in world.changes()], "calls": [name for name, _ in world.calls]}


server.add_tool(reset_world)
server.add_tool(what_changed)

if __name__ == "__main__":
    server.run()
