# Research: sources/arch-packaging/packages/polkit/0004-agent-helper-Send-standard-error-to-journal.patch

## Purpose
Routes `polkit-agent-helper` stderr to journald to avoid authentication session breakage caused by stderr inheriting the socket peer.

## Important symbols/config
- Modifies `data/polkit-agent-helper@.service.in`.
- Adds one unit directive: `StandardError=journal`.
- Patch message references upstream issue context and Arch packaging issue.

## Dependencies
Depends on systemd service semantics and socket-activated helper communication flow.

## Integration role
Operational hardening patch preventing protocol/log-stream interference during auth helper sessions.

## Risks
- Logging destination change may affect debugging expectations for environments without journal access.

## Study notes
Small one-line behavior fix with high practical impact; intentionally isolated for easier upstream/drop-in tracking.
