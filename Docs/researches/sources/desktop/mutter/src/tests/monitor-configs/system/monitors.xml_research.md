# Research: sources/desktop/mutter/src/tests/monitor-configs/system/monitors.xml

Source group: `group-011678-d40efbb6af61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/monitor-configs/system/monitors.xml`

### Purpose
Test fixture for Mutter monitor-configuration handling, specifically a **system-store** monitor layout in XML format (`version="2"`). It defines a minimal single-monitor setup used to validate parsing/loading and policy behavior in tests.

### Important Symbols / Configuration
- Root: `<monitors version="2">`
  - Indicates config schema version expected by Mutter monitor config code.
- Policy block:
  - `<policy><stores><store>system</store></stores></policy>`
  - Restricts/targets config source to the system configuration store.
- Layout:
  - `<layoutmode>logical</layoutmode>` uses logical-monitor coordinates rather than pure physical arrangement.
- One `<logicalmonitor>`:
  - Position: `<x>0</x>`, `<y>0</y>`
  - Primary flag: `<primary>yes</primary>`
- Backing physical monitor identity (`<monitorspec>`):
  - Connector: `DP-1`
  - Vendor/Product/Serial: synthetic identifiers (`MetaProduct's Inc.`, `MetaMonitor`, `0x123456`)
- Mode:
  - `640x480 @ 60` via `<width>`, `<height>`, `<rate>`

### Dependencies
- Depends on Mutter’s monitor-config XML parser and schema support for:
  - `version=2`
  - policy/store selection
  - logical monitor composition
  - monitor matching by connector/vendor/product/serial
  - mode selection fields
- No runtime code dependencies inside this file; it is data consumed by test infrastructure.

### Integration Role
- Acts as canonical input for tests under `src/tests/monitor-configs/system/`.
- Likely paired with assertions that:
  - system store is selected/accepted,
  - one logical monitor is created,
  - primary and geometry are honored,
  - monitor spec matching and mode application succeed.

### Risks / Edge Cases
- Brittle matching: tests may fail if parser semantics for connector/spec matching change.
- XML entity usage (`MetaProduct&apos;s Inc.`) verifies entity decoding; parser regressions could surface here.
- Minimal mode definition (integer rate only) may not cover fractional refresh or preferred-mode behavior.
- Single-monitor-only fixture does not exercise multi-monitor topology conflicts.

### Study Notes
- Compare with sibling fixtures (user store, multiple logical monitors, disabled monitors) to map full schema coverage.
- Track where `store=system` influences precedence/permissions in test code.
- Check whether serial format (`0x123456` string) is treated as opaque or normalized during matching.

