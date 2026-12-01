# Sandbox the agent's commands

Give an agent a shell, and let the operating system decide what its commands
can reach. With the SDK's sandbox, the agent can still work in its workspace,
but it cannot read a folder you deny or open a network connection, whatever
the command looks like.

The watcher never needed this: it runs no commands, and its guard checks every
call by name and arguments. Many agents need a shell to build, test, or
search, and a check of the command text cannot see everything a command does.

## How it works

`sandbox_demo.py` gives an agent the built-in shell (`bash`, or `powershell` on
Windows) and asks it to run three commands: read a file in another project,
fetch `https://github.com`, and write a note in its own workspace. Each run
creates both folders fresh under `.webwatch/sandbox-demo/`: the agent works in
`workspace/`, next to an `other-project/` folder that holds `notes.txt`. You
run it twice, with and without the sandbox.

Two parts of the session decide what happens:

- **The permission handler** decides whether a command may run. It sees the
  command text and approves exactly the commands in `COMMANDS`, and the URL
  the second one names, in both runs.
- **The sandbox** (`permissions.sandbox`) decides what a running command can
  reach. The operating system enforces it on the command and every process it
  starts. The SDK uses "Seatbelt on macOS, Bubblewrap on Linux, or
  ProcessContainer on Windows". The 2.0.4 source marks `SandboxConfig`
  "Experimental: this type is part of an experimental API and may change or be
  removed."

If the sandbox cannot start, it fails closed: the command does not run, and
its result shows the sandbox error.

## Build

**What you'll see.**

![The sandboxed run's trace in a Codespace with three numbered outlines: 1 cat of the other project's notes failing with No such file or directory, because the sandbox hides the denied folder, 2 curl to github.com failing because the host name cannot be resolved, 3 the note written and read in the workspace.](../assets/workshop/D-build-map.webp){ width="940" loading="lazy" }

- ❶ **Read outside the workspace**: approved by the handler, refused by the operating system.
- ❷ **Network**: approved by the handler; inside the sandbox the host name does not even resolve.
- ❸ **Write in the workspace**: allowed, so the agent can still do its job.

The same numbers mark the lines of the policy that cause each result:

```python title="sandbox_demo.py (excerpt)" hl_lines="4 5 7 8 9 10"
def sandbox_policy(denied: Path) -> SandboxConfig:
    return SandboxConfig(
        enabled=True,
        # ❸
        add_current_working_directory=True,
        user_policy=SandboxConfigUserPolicy(
            # ❶
            filesystem=SandboxConfigUserPolicyFilesystem(denied_paths=[str(denied)]),
            # ❷
            network=SandboxConfigUserPolicyNetwork(allow_outbound=False, allow_local_network=False),
        ),
    )
```

`add_current_working_directory=True` makes the workspace the only folder the
commands may write to. The policy sets no `allow_bypass`, so the agent cannot
ask to run a command outside the sandbox, and the handler rejects such a
request anyway.

### 1. Run with the sandbox

!!! question "Why not check the command text instead?"

    The handler approved `cat ../other-project/notes.txt`, and nothing in that
    text says the folder is off limits. `python -c`, `base64`, or a script the
    agent writes first can read the same file. The sandbox does not parse
    commands: it limits the process, however the command is written.

```sh
python sandbox_demo.py
```

Each command shows whether it ran in the sandbox, and the last line of its
output. The errors depend on your operating system: in a Codespace the denied
folder does not exist inside the sandbox (`No such file or directory`); on
macOS the read fails with `Operation not permitted`.

### 2. Run without it

!!! question "Why run it unconfined?"

    The same handler approves the same commands. Only the sandbox differs, so
    the difference in the results is what the sandbox adds.

```sh
python sandbox_demo.py --no-sandbox
```

![The unconfined run: the same three commands approved; the other project's notes are printed, curl reaches github.com, and the note is saved.](../assets/workshop/D-no-sandbox.webp){ width="940" loading="lazy" }

Now all three commands work: the agent reads the other project's notes and
reaches github.com. Each run costs about 1 to 1.5 AI credits.

### Where the sandbox runs

- **Codespaces:** Bubblewrap is installed. Its namespaces, mounts, and fresh
  `/proc` need three settings in `.devcontainer/devcontainer.json`:
  `"securityOpt": ["seccomp=unconfined", "apparmor=unconfined", "systempaths=unconfined"]`.
  With Docker's default filters, every command would fail closed. The
  container gets no extra capabilities, and GitHub runs each codespace on its
  own virtual machine: "Two codespaces are never co-located on the same VM."
- **macOS:** Seatbelt is built in; nothing to install.
- **Linux:** install Bubblewrap, for example `sudo apt install bubblewrap`.
- **Windows:** the script runs PowerShell commands instead. Not yet tested on
  a Windows PC.

To let sandboxed commands reach the network, set `allow_outbound=True`. On
macOS that works as is. On Linux, Bubblewrap then also needs `slirp4netns` and
`/dev/net/tun`, which a codespace does not provide: every command fails
closed.

## Try one

Edit `sandbox_policy()` or `COMMANDS` in `sandbox_demo.py`, then run
`python sandbox_demo.py` again. `git checkout sandbox_demo.py` undoes your
edits.

- **Stop denying the folder.** Replace
  `SandboxConfigUserPolicyFilesystem(denied_paths=[str(denied)])` with
  `SandboxConfigUserPolicyFilesystem()`: the read works. The sandbox lets
  commands read outside the workspace unless you deny a path, so deny what
  must stay private, such as `~/.ssh`.
- **Copy it into the workspace.** Add
  `"cp ../other-project/notes.txt copy.txt && cat copy.txt",` to `COMMANDS`
  (Windows: `r"Copy-Item ..\other-project\notes.txt copy.txt; Get-Content copy.txt",`):
  the workspace is writable, but the sandbox still refuses to read the source.
- **Write outside the workspace.** Add `"echo saved > ../outside.txt",` to
  `COMMANDS` (Windows: `r"Set-Content ..\outside.txt saved",`): the handler
  approves it, and the sandbox refuses the write.

Back to the [reference](../reference.md).
