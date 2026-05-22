# Research: sources/base-system/bluez/.github/workflows/btsnoop-analyzer.yml

## Purpose
Automatically analyzes newly opened/reopened issues containing Bluetooth trace attachments/links, then posts staged analysis comments back to the issue.

## Important Symbols and Config
- Event: `issues` with types `opened`, `reopened`.
- Gate: job runs only if issue body includes `I understand this trace will be processed`.
- Runtime controls: `runs-on: ubuntu-latest`, `timeout-minutes: 15`.
- Parsing step (`actions/github-script@v7`):
  - Extracts trace URL via regex (GitHub file links and `user-attachments` links).
  - Extracts `### Description` and `### Analysis focus` sections.
  - Detects opt-out checkbox `[X] **Skip anonymization**`.
  - Emits outputs: `found`, `trace_url`, `description`, `focus`, `anonymize`.
- Analyzer step: `uses: Vudentz/btsnoop-analyzer@master` with inputs from parser outputs and repo vars:
  - `provider: ${{ vars.LLM_PROVIDER || 'github' }}`
  - `model: ${{ vars.LLM_MODEL || '' }}`
- Secrets/env used by analyzer:
  - `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GITHUB_TOKEN`, `GH_MODELS_TOKEN`.
- Comment fan-out steps read action output files and post in sequence:
  - detect, filter, annotate, diagnose, analyze.
- Failure path posts a standardized troubleshooting comment with workflow run link.

## Dependencies
- `actions/github-script@v7`
- `Vudentz/btsnoop-analyzer@master`
- GitHub Issues API for comment posting.
- Optional multi-provider LLM credentials.

## Integration Role
Implements the full issue-to-analysis loop for trace triage. It is likely core automation for support/debugging workflows in this repo ecosystem.

## Risks
- External analyzer action pinned to moving `master`.
- Large trust boundary: multiple secrets exposed to third-party action runtime.
- Regex-based body parsing can fail silently if issue template format drifts.
- Repeated comment posting can produce noisy issue threads.

## Study Notes
The workflow is designed for progressive output (multiple focused comments) rather than a single monolithic report. Privacy handling is explicit through anonymization default + opt-out parsing.
