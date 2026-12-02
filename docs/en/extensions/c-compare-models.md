# Compare models

Keep the task, the tools, and the guards, and change only the model. Compare
what each one costs and what it notices.

## Try it

List the models your account can use for this watcher. Any listed model works,
including one that accepts a single image per prompt: the agent always views
one image.

```sh
python watch.py --list-models
```

Record a baseline with the default model and with another listed model, each
in its own output folder:

```sh
python watch.py http://127.0.0.1:8000/ --output .webwatch/compare-a
python watch.py http://127.0.0.1:8000/ --model <another-listed-model> --output .webwatch/compare-b
```

In `demo/index.html`, change the price line to
`<p class="price">$49 / month</p>`, then run both commands again.

!!! question "Why separate output folders?"

    Each output folder keeps its own baselines and session journals, so both
    models compare the same two versions of the page.

Compare the two changed runs:

- the AI credits line of each run;
- the observations in each `report.md`;
- the tool calls in each trace, including any `[blocked]` corrections.

A larger model can cost more AI credits per run. Each run here starts a new
session, with its own cap.

[Next: sandbox the agent's commands](d-sandbox-commands.md).
