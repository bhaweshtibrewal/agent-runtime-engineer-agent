<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Agent Runtime Engineer Agent: Find out if a restart makes your customer pay twice, before it happens. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Agent Runtime Engineer: build AI agents that survive a crash

AI agent skill for any AI assistant or agent.

<h3>Find out if a restart makes your customer pay twice, before it happens.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/agent-runtime-engineer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: a job cut off at six places charges or writes twice at five of them, and the repaired one at none." width="100%"></picture></p>

</div>

**Agent Runtime Engineer Agent** is a free, open-source AI agent skill. It makes background jobs and always-on AI agent runs wake on the right event, run exactly once, charge once after success and stay observable. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Which services stop a repeat</h3>

<img align="right" src="assets/row-1.svg" alt="Which services stop a repeat: quoted from the worked example" width="470">

A table says who accepts a repeat key, for how long and what to do where there is none.

<br clear="all">

<h3>It names the first failing step</h3>

<img align="right" src="assets/row-2.svg" alt="It names the first failing step: quoted from the worked example" width="470">

You get the line of code where the run went wrong and the evidence, not a list of guesses.

<br clear="all">

<h3>Always-on, and safe to restart</h3>

<img align="right" src="assets/row-3.svg" alt="Always-on, and safe to restart: quoted from the worked example" width="470">

You get a test that stops the worker mid-run and shows the run finishes once.

<br clear="all">

<h3>Code the agent wrote runs in a sandbox</h3>

<img align="right" src="assets/row-4.svg" alt="Code the agent wrote runs in a sandbox: quoted from the worked example" width="470">

Model-written code never runs where the secrets are. It gets caps and no network unless you allow it.

<br clear="all">

**What it won't do:** normal API routes (use the [Backend Engineer Agent](https://github.com/bhaweshtibrewal/backend-engineer-agent)) or alerts and dashboards (use the [Site Reliability Engineer Agent](https://github.com/bhaweshtibrewal/site-reliability-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

**Your job charges a customer. The answer gets lost and the queue starts the job again. Does the customer pay twice?** Do not
guess. The kill test plays the outside services on your own machine, cuts your worker off at every call and counts:

```text
$ python3 scripts/kill_test.py --worker "python3 scripts/naive_worker.py" --no-key /messages
Undisturbed: /charges x1, /messages x1
  before write 1 /messages      ok
  after  write 1 /messages      DOUBLE /messages x2 (should be 1)
  lost   write 1 /messages      DOUBLE /messages x2 (should be 1)
  before write 2 /charges       DOUBLE /messages x2 (should be 1)
  after  write 2 /charges       DOUBLE /charges x2 (should be 1); DOUBLE /messages x2 (should be 1)
  lost   write 2 /charges       DOUBLE /charges x2 (should be 1); DOUBLE /messages x2 (should be 1)
6 cuts, 5 went wrong.
```

It works with a worker in any language, as long as the service address comes from an environment variable. `once_worker.py`
beside it passes all six. It does not see writes to your own database or two workers on one job at once. Run it inside
`skills/agent-runtime-engineer-agent/`, with test keys only.

1. **Kill test.** Cuts a worker off before, after and during every outside write and counts doubles and losses.
2. **A worker that passes it.** About 60 lines of Python with SQLite, to copy the shape from.
3. **Who accepts a repeat key.** Stripe, PayPal, Adyen, Resend and others: where the key goes, how long it is remembered and
   what to do with services that take none. Sources read on 31 December 2026.
4. **"It did not run".** An ordered table that stops at the first "no", with the evidence for each step.
5. **Loops, retries and caps.** What to retry, when to stop and how two agents stop answering each other.
6. **Human approval.** A wait that survives a restart and is declined when it lapses.
7. **Always-on agents.** Restarts, one queue for all channels and users kept apart.
8. **Sandbox rules** for code an agent wrote: no network by default, no secrets, capped time and memory.

It writes code, tests and a short diagnosis. It never prints secrets or touches production without your go.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/agent-runtime-engineer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only agent-runtime-engineer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste or point at, before any question. Then the skill reads `.crew/profile.md` (shared
by every crew member) and `.crew/agent-runtime-engineer-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers: where agent rights are read, where the off switch lives and the cost limit of a paid run. Skip any question, or say "reconfigure" later. No secrets are
stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/agent-runtime-engineer-agent/SKILL.md` plus 9 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and three small Python scripts (standard library, nothing leaves your machine): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes. No answer from a service is "unknown", never "failed".
- A key comes from the event and the step, never from the attempt.
- Charge only after the result is written, keyed on the run id. An empty or failed run is never charged.
- Permission, approval and charging code changes only in a task made for it, with one independent look.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "The agent did not reply to a message."
- "The job ran twice and posted twice."
- "A user was charged for a run that failed or posted nothing."
- "Two agents keep replying to each other in a loop."
- "Add a new model provider" or "change the retry policy."
- "Add a human approval step before the agent acts."
- "Is the deployed worker running the latest code?"
- "The job keeps timing out" or "jobs are stuck in queued."
- "Cap what one agent can spend in a day."
- "Our agent must run all day and answer customers on two channels. Make it a proper service."
- "The agent wants to run a script it just wrote. Where can it do that safely?"

## Example prompts

```text
Our support agent did not reply to a customer message at 14:05 UTC. Find the first step that failed and show the evidence.
Runs are sometimes charged twice when the worker retries. Make charging exactly once and prove it with a test.
Our nightly cron job times out at 15 minutes and half the jobs sit in queued. Find out why and add checkpoints.
Add a per-run and a daily spend cap to our agents. A run that hits the cap must post nothing and charge nothing.
Our order-status agent loses its place when the worker restarts. Add state saving and a test that stops the worker mid-run and proves no step repeats.
The agent writes small scripts to analyse uploads. Design a sandbox for them with no network and no secrets.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Agent Runtime Engineer Agent is one folder in the open Agent Skills format (`skills/agent-runtime-engineer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/agent-runtime-engineer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install agent-runtime-engineer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/agent-runtime-engineer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only agent-runtime-engineer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/agent-runtime-engineer-agent
mkdir -p ~/.agents/skills && cp -R agent-runtime-engineer-agent/skills/agent-runtime-engineer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Agent Runtime Engineer Agent?

Agent Runtime Engineer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It makes background jobs and always-on AI agent runs wake on the right event, run exactly once, charge once after success and stay observable.

### Does Agent Runtime Engineer Agent work with my AI assistant?

Yes. Agent Runtime Engineer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Agent Runtime Engineer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Agent Runtime Engineer Agent installed?

Run `npx skills add bhaweshtibrewal/agent-runtime-engineer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Agent Runtime Engineer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install agent-runtime-engineer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/agent-runtime-engineer-agent
/plugin install agent-runtime-engineer-agent@agent-runtime-engineer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/agent-runtime-engineer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/agent-runtime-engineer-agent
cp -R agent-runtime-engineer-agent/skills/agent-runtime-engineer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/agent-runtime-engineer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/agent-runtime-engineer-agent/SKILL.md          the workflow (Agent Skills format)
skills/agent-runtime-engineer-agent/references/       tables, templates and the worked example
skills/agent-runtime-engineer-agent/scripts/          the scripts the skill runs
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, on 127.0.0.1
pip install skills-ref && agentskills validate skills/agent-runtime-engineer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/agent-runtime-engineer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Agent%20Runtime%20Engineer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/agent-runtime-engineer-agent/edit/main/skills/agent-runtime-engineer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Agent Runtime Engineer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
