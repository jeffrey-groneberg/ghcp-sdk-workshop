"""Your watcher: complete lessons 01 to 03 of the workshop guide.

watch.py is the working reference; workshop_support.py provides storage and guards.
Behind? `python checkpoints/restore.py 02` copies a lesson's finished file over this one.
"""

from copilot import CopilotClient, CopilotSession, ToolSet

from watch import SYSTEM_RULES, main
from workshop_support import MCP_TOOLS, RunContext, ToolGuard

TASK = (
    "Check this URL for meaningful changes since the previous run. Capture and compare "
    "screenshots, ignoring tiny rendering noise. Save a Markdown report with screenshots "
    "only if something changed."
)


def allowed_tools() -> ToolSet:
    allowed = ToolSet().add_builtin("view").add_custom("finish_run")
    for name in MCP_TOOLS:
        allowed.add_mcp(f"web-{name}")
    return allowed


async def build_session(
    client: CopilotClient, run: RunContext, guard: ToolGuard, model: str
) -> CopilotSession:
    return await client.create_session(
        model=model,
        inference={"allow_multiple_tool_calls": False},
        working_directory=str(run.directory),
        system_message={"mode": "append", "content": SYSTEM_RULES},
        tools={"available_tools": allowed_tools(), "definitions": [run.finish_tool()]},
        mcp={"servers": {"web": run.mcp_server()}},
        permissions={"on_request": guard.permission},
        hooks={"handlers": guard.hooks()},
        execution={"limits": {"max_ai_credits": run.max_ai_credits}},
    )


if __name__ == "__main__":
    main(session_factory=build_session, task=TASK)
