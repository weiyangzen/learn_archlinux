# Research: sources/base-system/bluez/.github/workflows/stale.yml

## Purpose
Automates stale issue/PR management by labeling and closing inactive items.

## Important Symbols and Config
- Schedule: daily cron `30 1 * * *`.
- Action: `actions/stale@v9`.
- Permissions:
  - `issues: write`
  - `pull-requests: write`
- Staleness policy:
  - stale after `30` days inactivity.
  - close `5` days after stale marking.
  - custom stale issue message included.

## Dependencies
- GitHub-maintained `actions/stale`.

## Integration Role
Repository hygiene automation to reduce backlog noise and surface actively maintained threads.

## Risks
- Limited configuration in file (no exempt labels shown), so valid long-running discussions could be auto-closed if not actively touched.
- No explicit stale PR message customization observed.

## Study Notes
Policy is aggressive but common for high-traffic repositories; maintainers should ensure exemptions are handled elsewhere if needed.
