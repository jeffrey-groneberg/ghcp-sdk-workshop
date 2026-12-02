# 认识监视器

启动你的智能体（agent）将要监视的页面，并熟悉你的文件。这一步还不调用模型。请先完成[准备工作](../getting-ready.md)。

## 启动演示页面 { #start-the-demo-page }

在仓库根目录中运行：

```sh
npm run demo
```

让这个终端保持运行，再打开第二个终端来做课程练习。以后再回来继续，比如在工作坊当天？用同样的方式重新启动演示页面。在 **Ports** 中，用 **Open in Browser** 打开端口 **8000**，并保持它为私有。智能体运行在 Codespace 内部，所以它始终使用 `http://127.0.0.1:8000/`，从不使用转发出来的 `app.github.dev` 地址。在本地工作？直接在浏览器中打开 `http://127.0.0.1:8000/`。

### 你要监视的页面 { #the-page-you-will-watch }

![演示页面 Orbit，带有三个编号框：1 价格 $19 / month，2 蓝色的发射标记圆形，3 并排的两张卡片。](../assets/workshop/00-build-map.webp){ width="1080" loading="lazy" }

- ❶ **价格**：你将在第 05 课中修改的文字。
- ❷ **发射标记**：一个 SVG 圆形，你将在第 05 课中修改它的颜色，但不改动任何文字。
- ❸ **卡片**：并排的两栏。修改布局是一个可选实验。

代码中用相同的编号标出生成它们的行。现在还不需要编辑任何内容：

```html title="demo/index.html（节选）" hl_lines="1 2 5 6 12 13"
<!-- ❸ -->
<div class="cards">
  <section>
    <h2>Starter plan</h2>
    <!-- ❶ -->
    <p class="price">$19 / month</p>
    <p>Includes 5 projects and email support.</p>
  </section>
  <section>
    <h2>Launch marker</h2>
    <svg width="200" height="180" viewBox="0 0 200 180" role="img" aria-label="Launch marker">
      <!-- ❷ -->
      <circle cx="100" cy="90" r="70" fill="#2563eb"/>
```

这个页面没有时间戳、广告、动画、cookie 或外部资源，因此在你编辑文件之前，每次运行看到的像素都完全相同。

## 你的文件和提供的文件 { #your-file-and-the-provided-ones }

| 文件 | 作用 |
| --- | --- |
| `starter.py` | **你的文件。**三个练习：目标、工具和会话。 |
| `watch.py` | 已提供。完成后的监视器及其命令行；`starter.py` 复用它的运行器。 |
| `workshop_support.py` | 已提供。运行文件夹、`finish_run` 工具、检查每次工具调用的守卫、把两次截图拼成一张的对比图，以及安全的报告写入。 |
| `playwright-mcp.config.json` | 已提供。Playwright MCP 如何启动 Chromium：无头模式、1280 × 800、不内联图片。 |
| `demo/index.html` | 你要监视和修改的页面。 |

!!! question "为什么有些文件是现成提供的？"

    存储、加锁、路径检查和报告写入在任何智能体应用中都很重要，但它们与 SDK 本身无关。把它们分开之后，`starter.py` 里只剩下你来这里要做的三个决定。

你可以随时阅读这些提供的文件，但不需要编辑它们。[参考](../reference.md#files)页面介绍了每一个文件。

运行尚未完成的 starter，看看你目前的进度：

```sh
python starter.py http://127.0.0.1:8000/
```

它会以 `starter.py: error: write your TASK in starter.py first` 停止，不会调用任何模型。

## 每节课的流程 { #how-each-lesson-works }

1. **了解原因。**每一步都先说明设计背后的原因。
2. **编写代码。**每个练习都给出一张约定表和一段标题为 **动手：starter.py** 的代码骨架：把它粘贴到 `starter.py` 中，替换掉原来的占位代码，然后补全 `TODO` 行。如果卡住了，下方折叠着参考答案。
3. **运行检查**，然后从实验中**试一试**其中一个。

每个练习替换 `starter.py` 中一个有标记的部分：先是以 `# Lesson 1: ...` 结尾的那一行，然后是写着 `# Lesson 2: ...` 和 `# Lesson 3: ...` 的函数。

进度落后了，或者改坏了什么？`python checkpoints/restore.py 02` 会先把你的文件备份到 `.checkpoint-backups/`，再用那节课完成后的 `starter.py` 覆盖它；`python checkpoints/restore.py undo` 可以把你的文件恢复回来。

## 试一试 { #try-one }

- **查看默认值。**运行 `python watch.py --help`，找出默认模型、总超时时间和 AI credits（AI 积分）上限。
- **阅读规则。**在 `watch.py` 顶部附近找到 `SYSTEM_RULES`：这些是常设指令，第 01 课中你的目标会和它们一起发送。

[下一课：给智能体一个目标](01-give-a-goal.md)。
