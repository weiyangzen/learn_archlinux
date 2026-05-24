# Research: sources/base-system/systemd/test/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy.service.d/compat.conf

Source group: `group-009006-3f13404879f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-65-ANALYZE/TEST-65-ANALYZE.units/loopy.service.d/compat.conf`

### Purpose
Drop-in unit configuration used by `TEST-65-ANALYZE` to add legacy-style dependency/install metadata to `loopy.service`, likely to exercise `systemd-analyze` behavior around recursive or cross-linked units.

### Important Symbols / Configuration
- `[Unit]`
  - `BindsTo=loopy2.service`
    - Strong runtime coupling: if `loopy2.service` stops/fails/disappears, `loopy.service` is stopped too.
- `[Install]`
  - `Also=loopy2.service`
    - During enable/disable operations on `loopy.service`, systemd also applies install actions to `loopy2.service`.

### Dependencies
- Hard reference to `loopy2.service` (must exist in test unit set for meaningful behavior).
- Relies on systemd unit drop-in merge semantics (`loopy.service.d/*.conf`).

### Integration Role
- Part of an integration test fixture (`TEST-65-ANALYZE.units`), not production unit logic.
- Likely paired with complementary config on `loopy2.service` to create dependency/install graph interactions (possibly loops) for analyzer validation.

### Risks / Edge Cases
- `BindsTo` can create cascading stop behavior; in looped test topologies this may trigger complex teardown chains.
- `Also=` may produce coupled enablement side effects, masking whether a unit was enabled directly vs transitively.
- If `loopy2.service` is missing, test outcomes may hinge on failure-path handling rather than intended graph analysis.

### Study Notes
- Compare with `loopy2.service` and any reciprocal drop-ins to confirm whether this is testing cycle detection vs compatibility output formatting.
- In systemd analysis, distinguish runtime dependency edges (`BindsTo`) from install-time edges (`Also`) since they affect different command paths.

