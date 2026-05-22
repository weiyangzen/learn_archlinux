# Research: sources/base-system/bluez/.github/workflows/btsnoop-analyze.yml

## Purpose
Dispatches Bluetooth trace analysis when a maintainer/user comments `/analyze` on a GitHub issue. It is a thin trigger wrapper around a reusable upstream workflow.

## Important Symbols and Config
- Event: `issue_comment` with type `created`.
- Guard condition:
  - `github.event.issue.pull_request == null` (issue only, not PR comments)
  - `contains(github.event.comment.body, '/analyze')`
- Permissions:
  - `issues: write`
  - `contents: read`
  - `models: read`
- Job implementation: `uses: Vudentz/btsnoop-analyzer/.github/workflows/analyze-on-mention.yml@master`
- Secret propagation: `secrets: inherit`.

## Dependencies
- GitHub reusable workflow support.
- External repo/workflow: `Vudentz/btsnoop-analyzer` (branch `master`).

## Integration Role
Acts as the repository-side opt-in entry point for manual, comment-driven btsnoop analysis without embedding analysis logic locally.

## Risks
- Pins to `@master` instead of immutable SHA; behavior can change unexpectedly.
- `secrets: inherit` may expose more secrets than required to the called workflow.

## Study Notes
This file intentionally stays small; most policy and processing behavior is delegated to the referenced reusable workflow.
