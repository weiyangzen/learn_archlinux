# Research: sources/base-system/systemd/test/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice.d/99-oom.conf

Source group: `group-008995-6d78f476cdca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-55-OOMD/TEST-55-OOMD.units/TEST-55-OOMD-workload.slice.d/99-oom.conf`

### Purpose
Drop-in override for a test workload slice in `TEST-55-OOMD`, ensuring OOMD memory-pressure behavior is explicitly enforced at the slice level during integration testing.

### Important symbols / configuration
- `[Slice]`: Applies settings to a systemd slice unit.
- `ManagedOOMMemoryPressure=kill`: Enables systemd-oomd action on sustained memory pressure, with kill policy.
- `ManagedOOMMemoryPressureLimit=20%`: Sets the memory pressure threshold to 20% for triggering managed OOM handling.
- Comment explains why this is a drop-in with a high numeric prefix (`99-`): to win precedence over distro-provided drop-ins (notably Fedora-style configs under `/usr/lib/systemd/user/slice.d/`).

### Dependencies
- systemd slice unit loading and drop-in merge semantics.
- systemd-oomd support for `ManagedOOMMemoryPressure*` directives.
- Test harness for `TEST-55-OOMD` that instantiates/uses this workload slice.

### Integration role
This file stabilizes test behavior across distributions by overriding potentially conflicting default/drop-in slice settings, so the OOMD integration test validates the intended pressure-triggered kill path.

### Risks / caveats
- If systemd version lacks or changes semantics for these directives, test behavior may drift/fail.
- A fixed `20%` limit may be environment-sensitive (host/kernel pressure accounting differences), potentially causing flaky trigger timing.
- Reliance on precedence via filename ordering can break if other higher-priority drop-ins are introduced.

### Study notes
- Key concept: drop-in precedence is central to deterministic test configuration.
- This config is intentionally minimal: only OOM-pressure knobs needed for the test are overridden.
- The comment is a portability hint: distro defaults can silently alter slice behavior unless explicitly superseded.

