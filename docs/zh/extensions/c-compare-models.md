# 比较模型

保持任务、工具和守卫不变，只更换模型。比较每个模型的成本，以及它注意到了什么。

## 动手试试 { #try-it }

列出你的账号可以用于这个监视器的模型。列出的任何模型都可以使用，包括每个提示词只接受一张图片的模型：智能体始终只查看一张图片。

```sh
python watch.py --list-models
```

分别用默认模型和列表中的另一个模型记录基线，每个模型使用自己的输出文件夹：

```sh
python watch.py http://127.0.0.1:8000/ --output .webwatch/compare-a
python watch.py http://127.0.0.1:8000/ --model <another-listed-model> --output .webwatch/compare-b
```

在 `demo/index.html` 中，把价格那一行改为 `<p class="price">$49 / month</p>`，然后再次运行这两条命令。

!!! question "为什么要用不同的输出文件夹？"

    每个输出文件夹都保存自己的基线和会话日志，因此两个模型比较的是页面的同样两个版本。

比较页面修改之后的这两次运行：

- 每次运行的 AI credits（AI 积分）行；
- 每份 `report.md` 中的观察结果；
- 每份跟踪输出中的工具调用，包括所有 `[blocked]` 纠正。

更大的模型每次运行可能会消耗更多的 AI credits。这里的每次运行都会开始一个新会话，有各自的上限。

[下一篇：用沙箱限制智能体的命令](d-sandbox-commands.md)。
