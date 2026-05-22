# Research: sources/base-system/bluez/doc/qualification/a2dp-pts.rst

## Purpose
This file records A2DP qualification test outcomes (PTS 8.5.2 Build 5), including minimal kernel/BlueZ versions, per-test PASS status, and operational pre/post conditions.

## Important symbols/config
- Test naming pattern: `A2DP/<ROLE>/<SUITE>/<CASE>` plus interop entries.
- Environment baseline:
- Kernel baseline repeatedly shown as `6.1`.
- BlueZ baseline mostly `5.69`, with AVP negative-path cases at `5.71`.
- IXIT requirement: `TSPX_player_feature_bitmask` must be set to `1FFAFFBBF3BFF9040800000000000000`.
- Operational hooks:
- Many AVP BI cases require stopping `wireplumber` and running `avtest --reject setconf --reject-code <code>`.
- Some SRC cases mention Lollypop playback and occasional inconclusive retries.
- One setup-sensitive case explicitly mentions RF-shielded box expectation.

## Dependencies
- Depends on BlueZ runtime tooling (`avtest`), user-session media stack (`wireplumber`), and local media player actions.
- Complements `a2dp-pics.rst`: PICS claims define intended capability; this file proves tested execution paths.

## Integration role
- Serves as traceable evidence artifact for qualification and regression history.
- Captures operational recipes required to reproduce negative/reject paths and media-control timing scenarios.

## Risks
- Reproducibility risk: test success depends on external session state (WirePlumber, media player state, pairing cache).
- Drift risk: a mix of BlueZ 5.69 and 5.71 baselines can confuse “known-good” interpretation if not version-pinned per case.
- Manual-step risk: human-triggered playback and “retry if inconclusive” steps reduce determinism.

## Study notes
- Treat comments/preconditions as mandatory execution logic, not optional notes.
- For regression triage, prioritize cases with reject-code injection because they validate error mapping behavior.
- Keep this synchronized with any PICS changes that alter selected A2DP features.
