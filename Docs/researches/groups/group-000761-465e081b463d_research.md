# Group Research Trace: group-000761-465e081b463d

## Scope Summary
This group covers seven GitHub Actions workflow files under `sources/base-system/bluez/.github/workflows/`. Collectively they implement CI, patch-style checks, stale triage, security scanning, repo synchronization, and issue-driven Bluetooth trace analysis.

## Cross-File Observations
- Core operational logic is heavily delegated to external BlueZ/Vudentz actions.
- Several workflows use moving refs (`@main`/`@master`), creating supply-chain drift risk.
- Secret-bearing workflows are concentrated in CI/sync/analyzer paths.
- Automation split is clear: PR quality (`ci`, `checkpatch`), security (`codacy`), maintenance (`stale`), syncing (`sync`), support triage (`btsnoop-*`).

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/.github/workflows/btsnoop-analyze.yml_research.md`
- `Docs/researches/sources/base-system/bluez/.github/workflows/btsnoop-analyzer.yml_research.md`
- `Docs/researches/sources/base-system/bluez/.github/workflows/checkpatch.yml_research.md`
- `Docs/researches/sources/base-system/bluez/.github/workflows/ci.yml_research.md`
- `Docs/researches/sources/base-system/bluez/.github/workflows/codacy.yml_research.md`
- `Docs/researches/sources/base-system/bluez/.github/workflows/stale.yml_research.md`
- `Docs/researches/sources/base-system/bluez/.github/workflows/sync.yml_research.md`
