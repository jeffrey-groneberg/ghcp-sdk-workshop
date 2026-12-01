# 用沙箱限制智能体的命令

给智能体（agent）一个 shell，并让操作系统决定它的命令能访问什么。有了 SDK 的沙箱，智能体仍然可以在自己的工作区中工作，但无论命令写成什么样，它都无法读取你禁止访问的文件夹，也无法打开网络连接。

监视器从来不需要这些：它不运行任何命令，它的守卫会按名称和参数检查每一次调用。很多智能体需要 shell 来构建、测试或搜索，而检查命令文本并不能看到一条命令实际做的所有事情。

## 工作原理 { #how-it-works }

`sandbox_demo.py` 给智能体提供内置的 shell（`bash`，在 Windows 上为 `powershell`），并让它运行三条命令：读取另一个项目中的文件、获取 `https://github.com`，以及在自己的工作区中写一条笔记。每次运行都会在 `.webwatch/sandbox-demo/` 下重新创建这两个文件夹：智能体在 `workspace/` 中工作，旁边是存放 `notes.txt` 的 `other-project/` 文件夹。你会运行它两次，一次启用沙箱，一次不启用。

会话中有两个部分决定会发生什么：

- **权限处理程序**决定一条命令能否运行。它能看到命令文本，并且在两次运行中都只批准 `COMMANDS` 中的命令，以及第二条命令中的 URL。
- **沙箱**（`permissions.sandbox`）决定正在运行的命令能访问什么。操作系统会对这条命令及其启动的每个进程强制执行沙箱限制。SDK 使用 "Seatbelt on macOS, Bubblewrap on Linux, or ProcessContainer on Windows"（在 macOS 上使用 Seatbelt，在 Linux 上使用 Bubblewrap，在 Windows 上使用 ProcessContainer）。2.0.4 源码把 `SandboxConfig` 标记为 "Experimental: this type is part of an experimental API and may change or be removed."（实验性：此类型属于实验性 API，可能会更改或被移除。）

如果沙箱无法启动，就会安全失败（fail closed）：命令不会运行，结果中会显示沙箱错误。

## 构建 { #build }

**你将看到的内容。**

![在 Codespace 中启用沙箱的那次运行的跟踪输出，带有三个编号框：1 对另一个项目笔记执行的 cat 失败，报错 No such file or directory，因为沙箱隐藏了被禁止访问的文件夹，2 对 github.com 执行的 curl 失败，因为无法解析主机名，3 在工作区中写入并读取笔记。](../assets/workshop/D-build-map.webp){ width="940" loading="lazy" }

- ❶ **读取工作区之外的内容**：处理程序批准了，操作系统拒绝了。
- ❷ **网络**：处理程序批准了；但在沙箱内，连主机名都无法解析。
- ❸ **在工作区中写入**：允许，因此智能体仍然可以完成它的工作。

策略中导致各个结果的代码行用相同的编号标出：

```python title="sandbox_demo.py（节选）" hl_lines="4 5 7 8 9 10"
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

`add_current_working_directory=True` 让工作区成为命令唯一可以写入的文件夹。策略没有设置 `allow_bypass`，因此智能体无法请求在沙箱之外运行命令，而且处理程序本来也会拒绝这样的请求。

### 1. 在沙箱中运行 { #1-run-with-the-sandbox }

!!! question "为什么不直接检查命令文本？"

    处理程序批准了 `cat ../other-project/notes.txt`，而这段文本中没有任何内容表明这个文件夹禁止访问。`python -c`、`base64`，或者智能体先写好的一个脚本，都能读取同一个文件。沙箱不解析命令：无论命令怎么写，它限制的都是进程。

```sh
python sandbox_demo.py
```

每条命令都会显示它是否在沙箱中运行，以及输出的最后一行。错误信息取决于你的操作系统：在 Codespace 中，被禁止访问的文件夹在沙箱内根本不存在（`No such file or directory`）；在 macOS 上，读取会以 `Operation not permitted` 失败。

### 2. 不用沙箱运行 { #2-run-without-it }

!!! question "为什么要在不受限制的情况下运行？"

    同一个处理程序批准同样的命令。只有沙箱不同，所以结果上的差异就是沙箱带来的效果。

```sh
python sandbox_demo.py --no-sandbox
```

![不受限制的运行：同样的三条命令都被批准；另一个项目的笔记被打印出来，curl 访问到了 github.com，笔记也已保存。](../assets/workshop/D-no-sandbox.webp){ width="940" loading="lazy" }

现在三条命令都成功了：智能体读到了另一个项目的笔记，也访问到了 github.com。每次运行大约花费 1 到 1.5 个 AI credits（AI 积分）。

### 沙箱在哪里可用 { #where-the-sandbox-runs }

- **Codespaces：**已安装 Bubblewrap。它的命名空间、挂载和全新的 `/proc` 需要 `.devcontainer/devcontainer.json` 中的三项设置：`"securityOpt": ["seccomp=unconfined", "apparmor=unconfined", "systempaths=unconfined"]`。在 Docker 的默认过滤规则下，每条命令都会安全失败，不会运行。容器不会获得额外的 Linux capabilities，并且 GitHub 在独立的虚拟机上运行每个 codespace："Two codespaces are never co-located on the same VM."（两个 codespace 永远不会位于同一台虚拟机上。）
- **macOS：**Seatbelt 是内置的，无需安装。
- **Linux：**安装 Bubblewrap，例如 `sudo apt install bubblewrap`。
- **Windows：**脚本会改为运行 PowerShell 命令。尚未在 Windows PC 上测试。

要让沙箱中的命令访问网络，请设置 `allow_outbound=True`。在 macOS 上，这样设置就能生效。在 Linux 上，Bubblewrap 还需要 `slirp4netns` 和 `/dev/net/tun`，而 codespace 不提供它们：每条命令都会安全失败，不会运行。

## 试一试 { #try-one }

编辑 `sandbox_demo.py` 中的 `sandbox_policy()` 或 `COMMANDS`，然后再次运行 `python sandbox_demo.py`。`git checkout sandbox_demo.py` 可以撤销你的修改。

- **不再禁止访问该文件夹。**把 `SandboxConfigUserPolicyFilesystem(denied_paths=[str(denied)])` 替换为 `SandboxConfigUserPolicyFilesystem()`：读取成功了。除非你禁止某个路径，否则沙箱允许命令读取工作区之外的内容，所以要禁止访问必须保密的内容，例如 `~/.ssh`。
- **把它复制到工作区。**在 `COMMANDS` 中加上 `"cp ../other-project/notes.txt copy.txt && cat copy.txt",`（Windows：`r"Copy-Item ..\other-project\notes.txt copy.txt; Get-Content copy.txt",`）：工作区可写，但沙箱仍然拒绝读取源文件。
- **在工作区之外写入。**在 `COMMANDS` 中加上 `"echo saved > ../outside.txt",`（Windows：`r"Set-Content ..\outside.txt saved",`）：处理程序批准了它，而沙箱拒绝了这次写入。

返回[参考](../reference.md)。
