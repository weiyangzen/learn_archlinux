# Research: sources/desktop/mutter/src/tests/monitor-configs/user/monitors.xml

Source group: `group-011679-347ea949f202`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/monitor-configs/user/monitors.xml`

### Purpose
Provides a minimal **user monitor configuration fixture** for Mutter tests, representing one logical display setup in XML schema `version="2"`.

### Important symbols / configuration
- Root: `<monitors version="2">` indicates monitor config schema version.
- `<layoutmode>logical</layoutmode>` selects logical layout coordinates rather than physical placement semantics.
- One `<logicalmonitor>` at `(x=0, y=0)` marked `<primary>yes</primary>`.
- Backing hardware identity (`<monitorspec>`):
  - `connector`: `DP-1`
  - `vendor`: `MetaProduct's Inc.`
  - `product`: `MetaMonitor`
  - `serial`: `0x123456`
- Requested mode:
  - `800x600 @ 60` (`<width>`, `<height>`, `<rate>`)

### Dependencies
- Consumed by Mutter’s monitor-config test machinery under `src/tests/monitor-configs`.
- Depends on Mutter’s XML parser and monitor matching logic for `monitorspec` and mode selection.
- Implicit dependency on schema expectations for version 2 fields/ordering.

### Integration role
- Acts as a deterministic input for tests validating:
  - user config deserialization,
  - monitor identity matching,
  - primary monitor assignment,
  - logical coordinate handling,
  - mode application.

### Risks / edge cases
- Fixture is very narrow (single monitor, single mode); may not cover multi-monitor conflict/merge behavior.
- Hardcoded connector/spec values may fail if tests assume dynamic connector naming conventions.
- Schema drift risk if parser expectations change (e.g., new required fields in version 2+).
- No scaling/transform/rotation fields, so those code paths are unexercised by this fixture.

### Study notes
- Compare with other fixtures in the same test tree for coverage of mirrored, tiled, disabled, or multi-output scenarios.
- Trace which test cases load this exact file to confirm expected assertions (primary flag, mode pick, matching precedence).
- Useful as a baseline “known-good minimal config” when debugging parser regressions.

