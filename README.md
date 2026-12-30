# AI Architecture Playbook

How I design data and AI systems: a reference architecture, an example proposal, decisions with their price, and templates that anyone can copy.

| Document | What it answers |
|---|---|
| [Reference architecture](docs/reference-architecture.md) | Which six layers does an AI platform need, which tools fit, and what do they cost? |
| [Principles](docs/principles.md) | One use case first, one team, plan for change |
| [Blueprints](docs/blueprints.md) | Document assistant, prediction or agent: which design, in which phases? |
| [Automation systems](docs/automation-systems.md) | How do I put limits, tools and approval around a model? |
| [MLOps and control](docs/mlops-and-control.md) | Versions, release gates, drift, rights, logs |
| [Automation levels](docs/automation-levels.md) | Rule, model, workflow or agent? |
| [Example proposal](docs/proposal.md) | How do I get from a problem to options, effort, plan, cost and risks? |
| [Decision log](docs/decision-log.md) | What did I choose, what did I give up, what would change it? |
| [Technology choice](docs/technology-choice.md) | AWS, Azure or Google Cloud, and when not to use a service |
| [Security](docs/security.md) | What can go wrong with an AI assistant, and what stops it? |
| [Governance](docs/governance.md) | How do rules become tests, rights and logs? |
| [Operations](docs/operations.md) | What do I check before a release and every day after it? |

**Templates:** [discovery workshop](templates/discovery-workshop.md), [decision record](templates/decision-record.md), [evaluation plan](templates/evaluation-plan.md), [risk register](templates/risk-register.md)

**Cost and effort model:** `python proposal/estimate.py` prints the numbers of the example proposal. Change an assumption and run it again.

## The working systems behind it
The documents speak of cases 1 to 7. Cases 1, 2 and 3 are in revenue-truth, 4 in well-watch, 5 in contract-finder, 6 in inbox-router and 7 in invoice-autopilot.

[revenue-truth](https://github.com/zfrv2/revenue-truth) (data platform and assistant), [well-watch](https://github.com/zfrv2/well-watch) (sensor data and alarms), [contract-finder](https://github.com/zfrv2/contract-finder) (search with rights), [inbox-router](https://github.com/zfrv2/inbox-router) (safe automation), [invoice-autopilot](https://github.com/zfrv2/invoice-autopilot) (workflow with a model inside)

## What this is
Demonstration work by Zafer Yorgancı, built with the help of AI coding tools. The client in the proposal is fictional. Prices were read from the AWS price list for Frankfurt on 30 December 2026.
