# 把运行时移出你的进程

SDK 2.0 把运行时加载到监视器自己的 Python 进程中。只需设置一个环境变量，就能像 SDK 1.x 那样改为把它作为子进程启动。

![托管运行时的两种方式。进程内：监视器的 Python 进程同时包含 SDK 和运行时。子进程：监视器把运行时作为独立进程启动，并通过 stdio 与它通信。](../assets/diagrams/runtime-hosting.webp){ width="960" height="540" loading="lazy" }

*由 MAI 生成的示意图。[查看原图](../assets/diagrams/runtime-hosting.webp)。*

## 工作原理 { #how-it-works }

`RuntimeConnection.for_default` 会读取 `COPILOT_SDK_DEFAULT_CONNECTION`。设为 `stdio` 时，SDK 把运行时作为子进程启动，并通过标准输入和标准输出与它通信。在代码中，可以用 `RuntimeConnection.for_spawned_stdio(...)` 显式选择这种方式。

!!! question "为什么要把它移出去？"

    进程内托管不需要额外的进程，但运行时一旦出故障，监视器进程也会随之结束。子进程可以隔离运行时故障，还可以拥有自己的环境。

## 动手试试 { #try-it }

运行参考实现的监视器，让运行时位于子进程中。在它运行期间，在第三个终端中列出进程；另外两个终端分别用于演示服务器和监视器：

=== "Codespaces、macOS 或 Linux"

    ```sh
    COPILOT_SDK_DEFAULT_CONNECTION=stdio python watch.py http://127.0.0.1:8000/
    ```

    ```sh
    ps -eo pid,ppid,command | grep -E "[w]atch\.py|[c]opilot-runtime"
    ```

    如果你用的是 GitHub CLI 备用方案，就把两者都放在命令前面：`env -u GITHUB_TOKEN -u GH_TOKEN COPILOT_SDK_DEFAULT_CONNECTION=stdio python watch.py http://127.0.0.1:8000/`。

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

使用 `stdio` 时，`copilot-runtime` 进程的父进程是监视器：它的父进程 ID 就是监视器的进程 ID。不设置这个变量再运行一次：监视器没有这样的子进程，因为运行时就在监视器内部运行。其他 `copilot-runtime` 进程（例如来自编辑器扩展的进程）有各自不同的父进程。

[下一篇：比较模型](c-compare-models.md)。
