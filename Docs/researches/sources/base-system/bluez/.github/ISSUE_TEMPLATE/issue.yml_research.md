# Research: sources/base-system/bluez/.github/ISSUE_TEMPLATE/issue.yml

## Purpose
This file defines a GitHub Issue Form template (`name: New issue`) for BlueZ bug/problem reports. It structures incoming issues so maintainers receive reproducible diagnostics, optional packet traces, and environment/version metadata.

## Important Symbols / Config
- Top-level form metadata:
  - `name: New issue`
  - `description: Report a bug or other problem`
  - `labels: []` (no auto-labeling)
- Form fields (`body` entries):
  - `description` (`textarea`, required): core bug description and expected behavior.
  - `reproduce` (`textarea`, optional): reproduction steps.
  - `trace-file` (`textarea`, optional): asks for `btmon.log` and references `btsnoop-analyzer`.
  - `focus-area` (`dropdown`, optional): analysis categories including connection, pairing/security, GATT, audio variants, L2CAP, scanning, disconnection, channel sounding.
  - `privacy` (`checkboxes`, optional): anonymization bypass option and third-party LLM processing acknowledgment.
  - `logs` (`textarea`, optional): additional logs with `journalctl -u bluetooth --boot 0 > bluetoothd.log` guidance.
  - `versions` (`textarea`, optional): BlueZ version, kernel version, problematic device.

## Dependencies
- GitHub Issue Forms YAML schema and rendering.
- Downstream analysis workflow expects btsnoop-compatible trace attachments.
- External analyzer reference: `https://github.com/Vudentz/btsnoop-analyzer`.
- Privacy flow mentions processing by a third-party LLM API.

## Integration Role
This template is the maintainer-facing intake contract for bug reports. It standardizes what users submit so triage and automated trace analysis can happen with less back-and-forth. It bridges user-provided artifacts (trace/logs/version info) into BlueZ debugging workflows.

## Risks / Gaps
- Privacy acknowledgment options are not marked required, so users may submit traces without explicit consent confirmation.
- `labels: []` means no automatic triage classification by template.
- Most technical fields are optional (`required: false`), which can reduce report quality.
- “Skip anonymization” option may expose MAC/device identity data if users do not understand impact.

## Study Notes
- The template is intentionally broad: it supports classic and LE Audio, protocol-level issues, and controller/stack-level diagnostics.
- The most operationally important field for deep debugging is `trace-file`; pairing it with `focus-area` likely drives analyzer behavior.
- Reproducibility quality depends primarily on `description`, `reproduce`, and `versions`; only `description` is strictly mandatory.
