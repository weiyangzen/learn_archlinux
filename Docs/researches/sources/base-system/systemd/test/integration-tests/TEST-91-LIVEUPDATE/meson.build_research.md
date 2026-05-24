# Research: sources/base-system/systemd/test/integration-tests/TEST-91-LIVEUPDATE/meson.build

Source group: `group-009032-ec09a0d2ec43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/integration-tests/TEST-91-LIVEUPDATE/meson.build`

### Purpose
Defines and registers integration test `TEST-91-LIVEUPDATE` by extending a shared `integration_test_template`, with boot/runtime settings tailored for live update behavior and FD-store persistence.

### Important Symbols / Configuration
- `integration_tests += [...]`: appends this test definition to the global integration test list.
- `'name': 'TEST-91-LIVEUPDATE'`: test identifier used by the systemd integration harness.
- `'configuration'`: layered override of template defaults:
  - `unit.DefaultDependencies = 'no'`: disables implicit unit dependency wiring, likely to control exact startup ordering/constraints during test.
  - `service.FileDescriptorStoreMax = '20'`: allows storing up to 20 FDs in service FD store.
  - `service.FileDescriptorStorePreserve = 'yes'`: keeps FD store across service lifecycle transitions relevant to update/reexec flows.
  - `service.NotifyAccess = 'all'`: broadens sd_notify sender access, useful in complex/update scenarios.
- `'cmdline'`:
  - `kho=on`
  - `liveupdate=on`
  - `systemd.minimum_uptime_sec=0` (removes minimum-uptime gate)
- `'storage': 'persistent'`: avoids ephemeral state; likely needed for update/preservation semantics.
- `'vm': true`, `'firmware': 'uefi'`: constrains execution environment to VM + UEFI.

### Dependencies
- Relies on pre-existing Meson symbols:
  - `integration_tests`
  - `integration_test_template`
- Depends on systemd integration test infrastructure interpreting:
  - nested `configuration` maps (`unit`, `service`)
  - kernel/boot `cmdline` options
  - VM/firmware/storage selectors.

### Integration Role
Acts as a specialization of the generic integration-test template for live-update pathways, explicitly configuring service FD-store behavior and boot knobs that can affect update/reexec timing and state carryover.

### Risks / Fragility
- `DefaultDependencies=no` can make unit behavior sensitive to missing explicit ordering.
- Environment-coupled settings (`vm`, `uefi`, persistent storage) may reduce portability and increase infra-specific failures.
- Cmdline flags (`kho`, `liveupdate`) assume kernel/test-image support; unsupported environments may fail early.
- `NotifyAccess=all` broadens notify surface; acceptable for test, but worth scrutinizing for accidental reuse patterns.

### Study Notes
- Trace where `integration_test_template` is defined to understand inherited defaults and what this file does *not* override.
- Inspect corresponding test scripts/unit files under `TEST-91-LIVEUPDATE` to map these Meson options to concrete assertions.
- Verify how harness consumes `systemd.minimum_uptime_sec=0` and whether it changes failure timing characteristics.

