# Move the runtime out of your process

SDK 2.0 loads the runtime into the watcher's own Python process. One
environment variable starts it as a child process instead, as SDK 1.x did.

![Two ways to host the runtime. In process: the watcher's Python process contains the SDK and the runtime. Child process: the watcher starts the runtime as a separate process and talks to it over stdio.](../assets/diagrams/runtime-hosting.webp){ width="960" height="540" loading="lazy" }

*MAI-generated diagram. [Full size](../assets/diagrams/runtime-hosting.webp).*

## How it works

`RuntimeConnection.for_default` honors `COPILOT_SDK_DEFAULT_CONNECTION`. With
`stdio`, the SDK starts the runtime as a child process and talks to it over
standard input and output. In code, `RuntimeConnection.for_spawned_stdio(...)`
selects it explicitly.

!!! question "Why would you move it out?"

    In-process hosting needs no extra process, but a runtime failure ends the
    watcher process too. A child process isolates runtime failures and can get
    its own environment.

## Try it

Run the reference watcher with the runtime in a child process. While it runs,
list the processes in a third terminal; the demo server and the watcher use
the other two:

=== "Codespaces, macOS, or Linux"

    ```sh
    COPILOT_SDK_DEFAULT_CONNECTION=stdio python watch.py http://127.0.0.1:8000/
    ```

    ```sh
    ps -eo pid,ppid,command | grep -E "[w]atch\.py|[c]opilot-runtime"
    ```

    With the GitHub CLI fallback, put both in front of the command:
    `env -u GITHUB_TOKEN -u GH_TOKEN COPILOT_SDK_DEFAULT_CONNECTION=stdio python watch.py http://127.0.0.1:8000/`.

=== "Windows"

    ```powershell
    $env:COPILOT_SDK_DEFAULT_CONNECTION = "stdio"
    python watch.py http://127.0.0.1:8000/
    Remove-Item Env:COPILOT_SDK_DEFAULT_CONNECTION
    ```

    ```powershell
    Get-CimInstance Win32_Process | Where-Object CommandLine -Match "watch\.py|copilot-runtime" |
      Select-Object ProcessId, ParentProcessId, Name
    ```

With `stdio`, a `copilot-runtime` process has the watcher as its parent: its
parent process ID is the watcher's process ID. Run again without the
variable: the watcher has no such child, because the runtime runs inside it.
Other `copilot-runtime` processes, for example from editor extensions, have
other parents.

[Next: compare models](c-compare-models.md).
