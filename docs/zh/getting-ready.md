# 准备工作

你需要一个已启用 GitHub Copilot 和支持视觉的模型的 GitHub 账号，并且有权限创建 Codespace。Codespace 的使用时长和 Copilot 的 AI credits（AI 积分）都计入你账号的额度，并受你所在组织的策略约束。请在工作坊开始前做好准备，大约需要五分钟。

## 创建 Codespace { #create-the-codespace }

已经从 README 打开了一个 Codespace？等到 **Workshop setup complete** 出现后，直接跳到[检查登录状态](#check-your-sign-in)。

1. 打开 `jeffrey-groneberg/ghcp-sdk-workshop` 的[创建 codespace 页面](https://codespaces.new/jeffrey-groneberg/ghcp-sdk-workshop)。保留默认的 `main` 分支和最小的机器类型，然后选择 **Create codespace**。
2. 等待终端打印出 **Workshop setup complete**。设置过程会安装 Python 3.12、Node 22、固定版本的 SDK 和 Playwright MCP 包、SDK 运行时，以及 Chromium 和它所需的 Linux 库。你的电脑上不会安装任何东西。

## 检查登录状态 { #check-your-sign-in }

在 Codespace 终端中运行：

```sh
python watch.py --list-models
```

第一行显示 SDK 登录所用的账号，例如 `Signed in as <your-login> (env)`。`(env)` 表示令牌来自环境变量，在 Codespace 中就是它的 `GITHUB_TOKEN`；改用下文的 GitHub CLI 备用方案后，这里会显示 `(gh-cli)`。下面的列表显示你的账号可以使用、并且支持 PNG 和双图输入的模型。这项检查不会运行智能体（agent），也不会发送提示词。

工作坊使用 `claude-haiku-4.5`。如果列表中没有它，请选一个列出的模型，并在每条 `starter.py` 和 `watch.py` 命令中加上 `--model NAME`；这个模型消耗的 AI credits 会和本指南中的数字不同。

![SDK 按顺序尝试五个凭据来源，并使用第一个已设置的来源：COPILOT_GITHUB_TOKEN、GH_TOKEN、GITHUB_TOKEN、已保存的 GitHub Copilot CLI 登录，以及 GitHub CLI 登录。在 Codespace 中，GITHUB_TOKEN 已经设置，并且属于你。](assets/diagrams/sign-in.webp){ width="960" height="540" loading="lazy" }

*由 MAI 生成的示意图。[查看原图](assets/diagrams/sign-in.webp)。*

!!! question "为什么没有登录步骤？"

    Codespace 的 `GITHUB_TOKEN` 属于它的所有者，因此带有你自己的 Copilot 访问权限。SDK 依次尝试 `COPILOT_GITHUB_TOKEN`、`GH_TOKEN`、`GITHUB_TOKEN`、已保存的 GitHub Copilot CLI 登录，最后是 GitHub CLI 登录，并使用找到的第一个。`watch.py` 自己不传递任何令牌。

### 如果 Codespace 令牌被拒绝 { #if-the-codespace-token-is-refused }

检查结果显示 `Not signed in to GitHub Copilot`，或者 `Signed in as` 后面是另一个账号？组织策略可能会拒绝 Codespace 令牌。这时请用 GitHub CLI 登录，并在不使用 Codespace 令牌的情况下运行监视器：

```sh
env -u GITHUB_TOKEN -u GH_TOKEN gh auth login --web --git-protocol https
env -u GITHUB_TOKEN -u GH_TOKEN python watch.py --list-models
```

复制一次性验证码，并在浏览器中批准。如果被问到是否要认证 Git，请回答 **No**：Codespaces 已经在管理 Git。课程中的每条 `python` 命令都要保留这个前缀，例如 `env -u GITHUB_TOKEN -u GH_TOKEN python starter.py http://127.0.0.1:8000/`。它只为这一条命令移除这两个变量，不会改变 Git 凭据或你的环境。

或者，把 `COPILOT_GITHUB_TOKEN` 设置为一个 [Codespaces 机密](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces)，其值为一个由你的个人账号拥有、带有 **Copilot Requests** 权限的细粒度个人访问令牌。让这个机密可以访问你创建 Codespace 时所用的仓库，然后停止并重新启动 Codespace：正在运行的 Codespace 要重启之后才能看到新的机密。

切勿共享令牌、`~/.config/gh` 或 `.webwatch/copilot-home`。设置过程从不替你登录，也从不发送模型请求。

继续阅读[认识监视器](lessons/00-meet-the-watcher.md)。

没有 Codespaces？请使用[本地设置](local-setup.md)。
