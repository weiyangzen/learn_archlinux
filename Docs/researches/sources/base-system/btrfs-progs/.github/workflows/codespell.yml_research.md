# Research: sources/base-system/btrfs-progs/.github/workflows/codespell.yml

## Purpose
Run typo detection on release-test and dedicated `codespell/**` branches.

## Important Symbols/Config
- Workflow name: `Codespell`.
- Trigger: `push` on `release-test` and `codespell/**`.
- Explicit repo permission: `contents: read`.
- Steps:
- Checkout.
- Install problem matcher (`codespell-project/codespell-problem-matcher@v1`).
- Run spell check action (`codespell-project/actions-codespell@v2`).
- Notes indicate config comes from `.codespellrc`.

## Dependencies
- Actions only; no custom apt install.
- Relies on `.codespellrc` in repository root for policy.

## Integration Role
Acts as a lightweight quality gate for text/docs hygiene without burdening devel/PR pipelines.

## Risks
- Not triggered for `devel` or PRs, so typos can land before this check runs.
- Effectiveness tied to `.codespellrc` coverage and ignore list quality.

## Study Notes
- Branch-scoped workflow keeps noise low and supports on-demand typo sweeps.
