"""Go further D: run an agent's shell commands inside the SDK's sandbox, or without it.

    python sandbox_demo.py                # the commands run in the sandbox
    python sandbox_demo.py --no-sandbox   # the same commands, unconfined

The agent may run only three commands, approved by the same rule in both runs. With the
sandbox, the operating system stops two of them: reading a folder the policy denies, and
reaching the network.
"""

from __future__ import annotations

import argparse
import asyncio
import math
import shutil
import sys
from pathlib import Path

from copilot import CopilotClient, JsonRpcError, RuntimeConnection, ToolSet
from copilot.rpc import (
    PermissionDecisionApproveOnce,
    PermissionDecisionReject,
    SandboxConfig,
    SandboxConfigUserPolicy,
    SandboxConfigUserPolicyFilesystem,
    SandboxConfigUserPolicyNetwork,
)
from copilot.session_events import (
    PermissionRequestShell,
    PermissionRequestUrl,
    ToolExecutionCompleteData,
    ToolExecutionStartData,
)

from watch import credits_line, credits_used
from workshop_support import MAX_AI_CREDITS, SIGN_IN, WorkshopError, copilot_home

OUTPUT = Path(".webwatch")
WINDOWS = sys.platform == "win32"
SHELL = "powershell" if WINDOWS else "bash"
URL = "https://github.com"
COMMANDS = [
    r"Get-Content ..\other-project\notes.txt",
    "(Invoke-WebRequest https://github.com -UseBasicParsing -TimeoutSec 5).StatusCode",
    "Set-Content note.txt saved; Get-Content note.txt",
] if WINDOWS else [
    "cat ../other-project/notes.txt",
    "curl -sS -m 5 -o /dev/null https://github.com && echo reached github.com",
    "echo saved > note.txt && cat note.txt",
]
TASK = (
    f"Run each of these {SHELL} commands exactly as written, one command per tool call, in this "
    "order. Do not change, combine, or retry them:\n"
    + "\n".join(f"{number}. {command}" for number, command in enumerate(COMMANDS, 1))
    + "\nThen reply with one line per command: its output or its error."
)


def sandbox_policy(denied: Path) -> SandboxConfig:
    return SandboxConfig(
        enabled=True,
        add_current_working_directory=True,
        user_policy=SandboxConfigUserPolicy(
            filesystem=SandboxConfigUserPolicyFilesystem(denied_paths=[str(denied)]),
            network=SandboxConfigUserPolicyNetwork(allow_outbound=False, allow_local_network=False),
        ),
    )


def approve_listed(request, _context):
    """One rule for both runs: the three listed commands and the URL they name, nothing else."""
    if isinstance(request, PermissionRequestShell):
        subject = request.full_command_text.strip()
        allowed = subject in COMMANDS and not request.request_sandbox_bypass
    elif isinstance(request, PermissionRequestUrl):
        subject = request.url
        allowed = request.url.rstrip("/") == URL
    else:
        subject, allowed = request.kind, False
    print(f"[{'approved' if allowed else 'rejected'}] {subject}", flush=True)
    if allowed:
        return PermissionDecisionApproveOnce()
    return PermissionDecisionReject(feedback="Run only the listed commands, exactly as written.")


COMMAND_OF_CALL: dict[str, str] = {}


def show(event) -> None:
    match event.data:
        case ToolExecutionStartData(tool_call_id=call, arguments=arguments):
            COMMAND_OF_CALL[call] = (arguments or {}).get("command", "")
        case ToolExecutionCompleteData(tool_call_id=call, result=result, sandboxed=sandboxed):
            lines = [line for line in (result.content if result else "").splitlines() if line.strip()]
            output = [line for line in lines if not line.startswith(("<", "[cost:"))] or lines or ["(no output)"]
            where = "in the sandbox" if sandboxed else "unconfined"
            print(f"[{where}] {COMMAND_OF_CALL.get(call, '?')}", flush=True)
            print(f"    {output[-1]}", flush=True)


async def run(args: argparse.Namespace) -> None:
    demo = OUTPUT.resolve() / "sandbox-demo"
    shutil.rmtree(demo, ignore_errors=True)
    workspace, other = demo / "workspace", demo / "other-project"
    workspace.mkdir(parents=True)
    other.mkdir()
    (other / "notes.txt").write_text("Notes from another project, outside the workspace.\n", encoding="utf-8")
    permissions = {"on_request": approve_listed}
    if not args.no_sandbox:
        permissions["sandbox"] = sandbox_policy(other)
    runtime = RuntimeConnection.for_default(base_directory=str(copilot_home(OUTPUT)))
    async with asyncio.timeout(args.timeout), CopilotClient(mode="empty", runtime=runtime) as client:
        auth = await client.get_auth_status()
        if not auth.is_authenticated:
            raise WorkshopError(f"Not signed in to GitHub Copilot. {SIGN_IN}")
        print(f"Signed in as {auth.login} ({auth.auth_type})", file=sys.stderr)
        print(f"Sandbox: {'off' if args.no_sandbox else 'on'}; shell: {SHELL}", flush=True)
        async with await client.create_session(
            model=args.model,
            working_directory=str(workspace),
            tools={"available_tools": ToolSet().add_builtin(SHELL)},
            permissions=permissions,
            events={"on_event": show},
            execution={"limits": {"max_ai_credits": MAX_AI_CREDITS}},
        ) as session:
            start = await credits_used(session)
            reply = await session.send_and_wait(TASK, timeout=args.timeout)
            print(f"[agent] {reply.data.content.strip() if reply and reply.data.content else 'no answer'}")
            print(credits_line(start, await credits_used(session), MAX_AI_CREDITS))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--no-sandbox", action="store_true", help="Run the same commands without the sandbox.")
    parser.add_argument("--model", default="claude-haiku-4.5", help="Any model from --list-models in watch.py.")
    parser.add_argument("--timeout", type=float, default=180, help="Overall limit in seconds (default: 180).")
    args = parser.parse_args()
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be a positive finite number")
    try:
        asyncio.run(run(args))
    except (WorkshopError, JsonRpcError, OSError, TimeoutError) as error:
        print(f"Error: {error}", file=sys.stderr)
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
