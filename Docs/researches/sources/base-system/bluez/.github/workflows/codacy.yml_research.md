# Research: sources/base-system/bluez/.github/workflows/codacy.yml

## Purpose
Performs scheduled and event-driven Codacy security analysis and uploads SARIF results into GitHub code scanning.

## Important Symbols and Config
- Triggers:
  - push to `master`
  - PR targeting `master`
  - weekly cron: `18 8 * * 4`
- Global permission: `contents: read`.
- Job permissions include `security-events: write` for SARIF upload.
- Analysis step:
  - `codacy/codacy-analysis-cli-action@d840f886...` (SHA pinned)
  - outputs `results.sarif`
  - uses `project-token: ${{ secrets.CODACY_PROJECT_TOKEN }}`
  - `gh-code-scanning-compat: true`
  - `max-allowed-issues: 2147483647` to avoid nonzero failure on findings.
- Upload step: `github/codeql-action/upload-sarif@v3`.

## Dependencies
- Codacy Analysis CLI action.
- GitHub Advanced Security SARIF ingestion.
- Codacy project token secret.

## Integration Role
Adds security static analysis signal into GitHub code scanning without blocking execution due to issue count, shifting merge gating decisions to GitHub policy/UI.

## Risks
- Branch hard-coded to `master`; may miss coverage if default branch changes.
- Upload action not SHA-pinned.
- Very high `max-allowed-issues` ensures report generation but can hide severity urgency unless additional policy exists.

## Study Notes
Compared to other workflows, this one has better supply-chain hygiene on the Codacy step (SHA pinning).
