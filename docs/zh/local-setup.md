# 本地设置

无法使用 Codespaces 时，请按此设置。你需要 Python 3.11 或更高版本、Node 22 或更高版本、Git，以及 [GitHub CLI](https://cli.github.com/)。

克隆仓库并进入仓库目录。如果 `gh auth status` 已经显示你的账号，可以跳过下面命令中的 `gh auth login`。

```sh
git clone https://github.com/jeffrey-groneberg/ghcp-sdk-workshop.git
cd ghcp-sdk-workshop
```

然后在仓库根目录中运行以下命令：

=== "macOS、Linux 或 WSL"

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

    在 Linux 或 WSL 上，请运行 `npm run browser:install -- --with-deps`，而不是 `npm run browser:install`；它还会安装浏览器所需的系统库。

    每打开一个新终端，都要先运行 `source .venv/bin/activate`。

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

    请使用 PowerShell。如果它拒绝运行 `Activate.ps1`，请运行 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` 后重试；该设置只对当前窗口生效。

    每打开一个新的 PowerShell 窗口，都要先运行 `.venv\Scripts\Activate.ps1`。本工作坊尚未在 Windows PC 上测试过；如果某一步失败，请改用 Codespaces。

如果你的 shell 中设置了 `GH_TOKEN` 或 `GITHUB_TOKEN`，SDK 会优先使用它。请检查 `Signed in as` 这一行。若要改用你的 GitHub CLI 登录，请为监视器移除这两个变量：

=== "macOS、Linux 或 WSL"

    ```sh
    env -u GITHUB_TOKEN -u GH_TOKEN python watch.py --list-models
    ```

    每条监视器命令都要保留 `env -u GITHUB_TOKEN -u GH_TOKEN` 前缀。

=== "Windows"

    ```powershell
    Remove-Item Env:GITHUB_TOKEN, Env:GH_TOKEN -ErrorAction Ignore
    python watch.py --list-models
    ```

    这只会从当前 PowerShell 窗口中移除这两个变量；请在运行监视器的那个窗口中执行。

继续阅读[认识监视器](lessons/00-meet-the-watcher.md)。课程会在仓库根目录下使用两个终端，一个运行 `npm run demo`，另一个运行监视器；在 Windows 上，两个都是 PowerShell 窗口。在本地，请直接在浏览器中打开 `http://127.0.0.1:8000/`，而不是使用 **Ports**。
