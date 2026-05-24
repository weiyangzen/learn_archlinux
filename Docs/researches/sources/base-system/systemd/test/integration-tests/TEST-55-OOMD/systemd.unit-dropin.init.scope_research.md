# Research: sources/base-system/systemd/test/integration-tests/TEST-55-OOMD/systemd.unit-dropin.init.scope

Source group: `group-008993-c261e9f89d51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/integration-tests/TEST-55-OOMD/meson.build`

- **Purpose**
  - Registers `TEST-55-OOMD` as an integration test in the Meson test aggregation (`integration_tests += [...]`).
  - Customizes the shared `integration_test_template` for this test directory.

- **Important symbols/configuration**
  - `integration_test_template + { ... }`: clones/overrides template fields.
  - `'name' : fs.name(meson.current_source_dir())`: test name derived from current directory name.
  - `'credentials'`: extends template credentials with:
    - `files('systemd.unit-dropin.init.scope')` (local drop-in file).
    - `'systemd.unit-dropin.user@.service~20-defaults-SUSE='` (masking entry; empty value indicates disable/mask behavior in this credential mechanism).
  - `'vm' : true`: forces VM-based execution.

- **Dependencies**
  - Meson functions/objects: `fs`, `meson.current_source_dir()`, `files(...)`.
  - Predefined `integration_test_template` structure and credential-handling semantics in surrounding test framework.
  - The companion drop-in file `systemd.unit-dropin.init.scope`.

- **Integration role**
  - Bridges test-specific runtime configuration into the common systemd integration-test harness.
  - Adds distro-compat handling for OpenSUSE (per inline comment) to keep behavior consistent across environments.

- **Risks**
  - Distro-specific masking may hide real regressions in user-manager delegation behavior.
  - If credential key naming conventions change, the SUSE mask string may silently stop applying.
  - Reliance on VM mode may increase runtime and reduce coverage parity with non-VM paths.

- **Study notes**
  - Trace where credential strings like `systemd.unit-dropin.*` are parsed/applied in the integration harness.
  - Verify how “empty assignment” (`...=`) maps to masking semantics.
  - Compare with other integration tests that apply distro-specific drop-in masking.

---

### FILE: `sources/base-system/systemd/test/integration-tests/TEST-55-OOMD/systemd.unit-dropin.init.scope`

- **Purpose**
  - Provides a systemd scope drop-in used by `TEST-55-OOMD` to control memory limits for `init.scope` during test execution.

- **Important symbols/configuration**
  - `[Scope]` section.
  - `MemoryHigh=infinity`: removes steady-state `MemoryHigh` throttling cap.
  - `StartupMemoryHigh=10G`: sets startup-phase high memory threshold to 10 GiB.

- **Dependencies**
  - Consumed via Meson test credentials (from the companion `meson.build`).
  - Depends on systemd unit property semantics for scope units (`MemoryHigh`, `StartupMemoryHigh`) and cgroup memory controller behavior.

- **Integration role**
  - Shapes memory-pressure behavior so OOMD-related assertions in `TEST-55-OOMD` run under intended limits/thresholds.
  - Likely prevents premature throttling during startup while still bounding startup behavior.

- **Risks**
  - Large fixed `10G` startup threshold may be mismatched on constrained CI runners.
  - Behavior can vary if memory controller delegation/policies differ by distro/kernel/cgroup setup.
  - `infinity` may reduce sensitivity to regressions tied to `MemoryHigh` handling in steady state.

- **Study notes**
  - Confirm exact test expectations around OOMD triggers vs throttling in `init.scope`.
  - Check whether `StartupMemoryHigh` is explicitly required for reproducibility across CI environments.
  - Compare with other OOMD tests to understand why `init.scope` is overridden here specifically.

