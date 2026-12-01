# Local setup

Use this setup when Codespaces is not available. You need Python 3.11 or
later, Node 22 or later, Git, and the [GitHub CLI](https://cli.github.com/).

Clone the repository and change into it. Skip `gh auth login` in the commands
below if `gh auth status` already shows your account.

```sh
git clone https://github.com/jeffrey-groneberg/ghcp-sdk-workshop.git
cd ghcp-sdk-workshop
```

Then run these commands from the repository root:

=== "macOS, Linux, or WSL"

    ```sh
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    npm ci
    npm run browser:install
    python -m copilot download-runtime --in-process
    gh auth login
    python watch.py --list-models
    ```

    On Linux or WSL, run `npm run browser:install -- --with-deps` instead of
    `npm run browser:install`; it also installs the browser's system
    libraries.

    In every new terminal, run `source .venv/bin/activate` first.

=== "Windows"

    ```powershell
    py -m venv .venv
    .venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    npm ci
    npm run browser:install
    python -m copilot download-runtime --in-process
    gh auth login
    python watch.py --list-models
    ```

    Use PowerShell. If it refuses to run `Activate.ps1`, run
    `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` and try
    again; this applies to the current window only.

    In every new PowerShell window, run `.venv\Scripts\Activate.ps1` first.
    The workshop has not been tested on a Windows PC yet; if a step fails,
    use Codespaces.

If `GH_TOKEN` or `GITHUB_TOKEN` is set in your shell, the SDK uses it first.
Check the `Signed in as` line. To use your GitHub CLI login instead, remove the
two variables for the watcher:

=== "macOS, Linux, or WSL"

    ```sh
    env -u GITHUB_TOKEN -u GH_TOKEN python watch.py --list-models
    ```

    Keep the `env -u GITHUB_TOKEN -u GH_TOKEN` prefix on every watcher
    command.

=== "Windows"

    ```powershell
    Remove-Item Env:GITHUB_TOKEN, Env:GH_TOKEN -ErrorAction Ignore
    python watch.py --list-models
    ```

    This removes the two variables from the current PowerShell window only;
    do it in the window where you run the watcher.

Continue to [Meet the watcher](lessons/00-meet-the-watcher.md). The lessons
use two terminals from the repository root, one for `npm run demo` and one for
the watcher; on Windows, both are PowerShell windows. Locally, open
`http://127.0.0.1:8000/` in your browser instead of using **Ports**.
