# 修改文字和图片

修改演示页面两次：先改价格，再只改颜色。每次智能体（agent）都会在 `comparison.png` 中比较两次截图并判定为 `changed`，然后你的代码会写一份附带证据的报告。

![一个运行文件夹包含 before.png、after.png、comparison.png、report.md、outcome.json 和 snapshot.json。智能体调用 finish_run 暂存决定；Python 写入报告和 JSON 文件，然后才把 latest.json 更新为新的基线。](../assets/diagrams/run-artifacts.webp){ width="960" height="540" loading="lazy" }

*由 MAI 生成的示意图。[查看原图](../assets/diagrams/run-artifacts.webp)。*

## 工作原理 { #how-it-works }

智能体不写报告，也不写任何 JSON；它唯一写入的文件是截图，保存在运行器指定的路径上。它调用 `finish_run`，传入状态、摘要和观察结果，守卫检查这个决定是否与本次运行相符。然后由 Python 写报告：它转义智能体的文本，加上 URL、捕获时间以及指向 `before.png` 和 `after.png` 的相对链接，最后才在 `latest.json` 中推进基线。被中断或未完成的运行永远不会推进基线。

## 构建 { #build }

**你将看到的内容。**

![Markdown 预览中的变化报告，带有三个编号框：1 摘要和观察到的变化，2 URL 和捕获时间，3 修改前后的截图。](../assets/workshop/05-build-map.webp){ width="900" loading="lazy" }

- ❶ **摘要和观察到的变化**：智能体的原话，来自它的 `finish_run` 调用。
- ❷ **URL 和捕获时间**：由 Python 添加。
- ❸ **修改前后的截图**：由 Python 链接；智能体无法选择输出路径。

本课中你编辑的是页面，而不是 `starter.py`。编号标出了生成每个部分的代码：

```python title="workshop_support.py（节选）" hl_lines="1 2 3 4 6 7 8 9 11 12 13"
# ❶
status: Literal["baseline", "unchanged", "changed"]
summary: str = Field(min_length=1, max_length=2000, description="A short plain-text conclusion.")
changes: list[Observation] = Field(
...
# ❷
f"**URL:** {markdown_text(self.url)}",
f"**Before:** {self.previous.captured_at.isoformat()}",
f"**After:** {self.captured_at.isoformat()}", "",
...
# ❸
"### Before", "", "![Before](before.png)", "",
"### After", "", "![After](after.png)", "",
```

### 1. 修改价格 { #1-change-the-price }

!!! question "为什么先从文字开始？"

    文字变化是简单的情况：即使只比较页面文本也能发现它。在处理更难的情况之前，它先让你看到一份完整的报告。

在 `demo/index.html` 中，把 `<p class="price">$19 / month</p>` 替换为：

```html title="demo/index.html"
<p class="price">$29 / month</p>
```

保存文件，然后运行同样的命令：

```sh
python starter.py http://127.0.0.1:8000/
```

预期会看到 `Outcome: changed` 和一个 `Report:` 路径。打开报告，在命令面板中运行 **Markdown: Open Preview**，就能看到和图中一样的效果；在本地，任何 Markdown 查看器都可以。

### 2. 只修改颜色 { #2-change-only-the-color }

!!! question "为什么要修改颜色？"

    文字没有任何变化，所以只比较页面文本会漏掉它。`view` 把像素交给模型，由智能体判断这个差异是否重要。

在 `demo/index.html` 中，把 `<circle cx="100" cy="90" r="70" fill="#2563eb"/>` 替换为：

```html title="demo/index.html"
<circle cx="100" cy="90" r="70" fill="#16a34a"/>
```

再运行一次。智能体应该会报告标记的新颜色。在我们录制的运行中，它的摘要写道："The Launch marker badge icon color changed from blue to green."（发射标记徽章图标的颜色从蓝色变成了绿色。）

![编辑前后的发射标记卡片：圆形从蓝色变为绿色；文字没有变化。](../assets/workshop/05-image-change.webp){ width="1060" loading="lazy" }

### 运行文件夹 { #the-run-folder }

一次判定为变化的运行会留下一个可以整体带走的文件夹：

```text
before.png            the previous run's screenshot
after.png             this run's screenshot
comparison.png        both side by side: the image the agent viewed
report.md             the change report
outcome.json          the decision the agent staged
snapshot.json         URL, capture time, image hash, status, and session ID
page-<time>.yml       Playwright MCP's page snapshot
console-<time>.log    Playwright MCP's console log
```

每个运行文件夹都位于 `.webwatch/` 中，也就是第 03 课介绍的监视器输出文件夹，在本工作坊中位于仓库根目录，路径为 `.webwatch/<page-key>/runs/<run-id>/`，其中 `<page-key>` 是 URL 和截图环境（浏览器设置、浏览器版本和平台）的哈希值。每次运行都会在 `Artifacts:` 行打印它的文件夹。要列出目前所有的报告：

```sh
ls .webwatch/*/runs/*/report.md
```

在 PowerShell 中，请使用 `Get-ChildItem .webwatch -Recurse -Filter report.md`。Git 会忽略 `.webwatch/`，`--output DIR` 可以把它放到别处。

**赶上进度：**本课不修改代码。如果页面改错了，`git checkout demo/index.html` 可以恢复原始页面。

## 试一试 { #try-one }

- **修改布局。**在 `demo/index.html` 的 `<style>` 块中，把 `grid-template-columns: 1fr 1fr;` 改为 `grid-template-columns: 1fr;`，然后运行：卡片会上下堆叠。
- **撤销所有修改。**运行 `git checkout demo/index.html`，然后运行 `python starter.py http://127.0.0.1:8000/`：页面又变了，这次是变回原样。

[下一课：回顾边界](06-review-the-boundaries.md)。
