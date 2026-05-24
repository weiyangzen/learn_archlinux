# Research: sources/desktop/qtbase/src/plugins/platforms/windows/openglblacklists/default.json

Source group: `group-014634-c68f79800413`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/windows/openglblacklists/default.json`

### Purpose
Defines Qt’s built-in Windows GPU/driver blacklist (version `5.6`) for graphics backend safety fallbacks. It encodes known-bad hardware/driver combinations and maps them to feature disable flags to avoid crashes, hangs, or unsupported rendering paths.

### Important symbols / configuration
- Top-level metadata:
  - `name`: human-readable policy label.
  - `version`: schema/data version (`5.6`).
  - `entries`: ordered rule list.
- Per-entry match fields:
  - `id`: stable rule identifier.
  - `description`: rationale, often with `QTBUG-*` reference.
  - `vendor_id`, optional `device_id[]`: PCI vendor/device matching.
  - `os.type`: constrained to `win` in this file.
  - optional `driver_version`: comparator (`op`) + string value.
- Action field:
  - `features[]` toggles disabled capabilities:
  - `disable_desktopgl`, `disable_angle`, `disable_d3d11`, `disable_d3d9`, `disable_rotation`, `disable_program_cache`.

### Dependencies
- Consumed by Qt Windows platform/OpenGL capability selection logic that:
  - Detects GPU vendor/device and driver version.
  - Evaluates blacklist predicates.
  - Applies feature-disable flags before backend initialization.
- Implicit dependency on consistent PCI IDs and driver version parsing semantics.

### Integration role
Acts as a policy layer between runtime GPU detection and renderer/backend selection. It steers Qt toward safer fallbacks on problematic systems (notably multiple Intel generations, one AMD FirePro case, and Standard VGA), reducing crash rates and instability in production.

### Risks
- Staleness risk: static blacklist may over-block newer fixed drivers/hardware.
- Version comparison risk: driver strings must be parsed consistently; malformed or vendor-specific formats can misclassify.
- Broad rules risk: e.g., Intel-wide rule with `< 32.0.0.0` for program cache may disable optimization on many devices.
- Maintenance burden: bug-linked entries need periodic reevaluation as upstream drivers evolve.

### Study notes
- Rule intent is heavily issue-driven (`QTBUG-*`), good anchor points for historical context.
- Feature flags represent mitigation granularity:
  - backend exclusion (`disable_desktopgl`, `disable_angle`, `disable_d3d*`)
  - behavioral workaround (`disable_rotation`)
  - optimization/workflow workaround (`disable_program_cache`).
- Entry ordering may matter if consumer applies first-match/aggregate logic; verify matching strategy in loader code when studying behavior.

