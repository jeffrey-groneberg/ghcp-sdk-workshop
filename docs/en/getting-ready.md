# Getting ready

You need a GitHub account with GitHub Copilot and a vision-capable model
enabled, and permission to create a Codespace. Codespace hours and Copilot
AI credits come from your account's allowances, and your organization's
policies apply. Get ready before the workshop; it takes about five minutes.

## Create the Codespace

Opened one from the README already? Wait for **Workshop setup complete**, then
skip to [Check your sign-in](#check-your-sign-in).

1. Open [Create a codespace](https://codespaces.new/jeffrey-groneberg/ghcp-sdk-workshop)
   for `jeffrey-groneberg/ghcp-sdk-workshop`. Keep the default `main` branch
   and the smallest machine type, then choose **Create codespace**.
2. Wait until the terminal prints **Workshop setup complete**. Setup installs
   Python 3.12, Node 22, the pinned SDK and Playwright MCP packages, the SDK
   runtime, and Chromium with its Linux libraries. Nothing is installed on
   your computer.

## Check your sign-in

In the Codespace terminal, run:

```sh
python watch.py --list-models
```

The first line names the account the SDK signed in with, for example
`Signed in as <your-login> (env)`. `(env)` means the token came from an
environment variable, in a Codespace its `GITHUB_TOKEN`; after the GitHub CLI
fallback below, it reads `(gh-cli)`. The list below it shows the models your
account can use with PNG and two-image support. This check does not run the
agent or send a prompt.

The workshop uses `claude-haiku-4.5`. If it is not listed, pick a listed model
and add `--model NAME` to every `starter.py` and `watch.py` command; its AI
credit costs will differ from the ones in this guide.

![The SDK tries five credential sources in order and uses the first one that is set: COPILOT_GITHUB_TOKEN, GH_TOKEN, GITHUB_TOKEN, a stored GitHub Copilot CLI login, and the GitHub CLI login. In a Codespace, GITHUB_TOKEN is set and belongs to you.](assets/diagrams/sign-in.webp){ width="960" height="540" loading="lazy" }

*MAI-generated diagram. [Full size](assets/diagrams/sign-in.webp).*

!!! question "Why is there no login step?"

    A Codespace's `GITHUB_TOKEN` belongs to its owner, so it carries your own
    Copilot access. The SDK tries `COPILOT_GITHUB_TOKEN`, `GH_TOKEN`,
    `GITHUB_TOKEN`, a stored GitHub Copilot CLI login, and then the GitHub CLI
    login, and uses the first it finds. `watch.py` passes no token of its own.

### If the Codespace token is refused

The check says `Not signed in to GitHub Copilot`, or `Signed in as` names
another account? An organization policy can refuse the Codespace token. Then
sign in with the GitHub CLI, and run the watcher without the Codespace token:

```sh
env -u GITHUB_TOKEN -u GH_TOKEN gh auth login --web --git-protocol https
env -u GITHUB_TOKEN -u GH_TOKEN python watch.py --list-models
```

Copy the one-time code and approve it in the browser. If you are asked to
authenticate Git, answer **No**: Codespaces already manages Git. Keep the
prefix on every `python` command in the lessons, for example
`env -u GITHUB_TOKEN -u GH_TOKEN python starter.py http://127.0.0.1:8000/`.
It removes the two variables for that one command only and does not change
Git credentials or your environment.

Alternatively, set `COPILOT_GITHUB_TOKEN` as a
[Codespaces secret](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces)
to a fine-grained personal access token owned by your personal account, with
the **Copilot Requests** permission. Give the secret access to the repository
your Codespace was created from, then stop and restart the Codespace: a
running Codespace sees a new secret only after a restart.

Never share tokens, `~/.config/gh`, or `.webwatch/copilot-home`. Setup never
signs in for you and never sends a model request.

Continue to [Meet the watcher](lessons/00-meet-the-watcher.md).

No Codespaces? Use [local setup](local-setup.md).
