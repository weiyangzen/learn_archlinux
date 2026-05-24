# Research: sources/base-system/systemd/test/integration-tests/TEST-90-RESTRICT-FSACCESS/meson.build

Source group: `group-009031-ea770cbf01b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/integration-tests/TEST-90-RESTRICT-FSACCESS/meson.build`

### Purpose
Defines three integration-test variants for `TEST-90-RESTRICT-FSACCESS`, each targeting a different dm-verity/signature-validation path:
1. `config` parsing/error-path behavior (no signature enforcement).
2. `enforce` behavior with `dm_verity.require_signatures=1` and firmware-enabled trust path.
3. `dm-verity-keyring` behavior with `.dm-verity` keyring provisioning and no SecureBoot/platform-keyring dependency.

### Important symbols / configuration
- `integration_tests += [ integration_test_template + { ... } ]`: appends derived test definitions.
- `name`:
  - base dir name for config subtest.
  - `-enforce` and `-dm-verity-keyring` suffixes for specialized runs.
- `vm: true`: all run in VM-backed integration mode.
- `firmware: 'auto'`:
  - explicitly set for `config` and `enforce`; omitted for keyring subtest.
- `cmdline` additions:
  - `dm_verity.require_signatures=1` for enforce/keyring scenarios.
  - `dm_verity.keyring_unsealed=1` only for dm-verity-keyring scenario.
- `configuration.env.TEST_MATCH_SUBTEST` selects in-script subtest branch:
  - `config`, `enforce`, `dm-verity-keyring`.
- `configuration.command` is set explicitly for enforce/keyring to invoke:
  - `/usr/lib/systemd/tests/testdata/units/<testdir>.sh`.

### Dependencies
- Meson variables/functions: `integration_test_template`, `integration_tests`, `fs.name()`, `meson.current_source_dir()`.
- External test script at `/usr/lib/systemd/tests/testdata/units/<dir>.sh`.
- Kernel/runtime support for dm-verity signature features (notably keyring path for newer kernels, as noted in comments).
- VM/firmware behavior in systemd test infrastructure.

### Integration role
This file is the test registration/orchestration layer: it wires one logical test directory into multiple CI-executed scenarios so the same test logic script can validate:
- parser/config failure behavior,
- policy enforcement under SecureBoot-style trust,
- alternative trust bootstrap via `.dm-verity` keyring.

### Risks
- Behavior is sensitive to kernel feature availability and boot environment details; missing support can cause false negatives.
- Reliance on subtest dispatch via env var (`TEST_MATCH_SUBTEST`) creates coupling to shell-script internals.
- Differences in firmware defaults or VM boot mode may silently alter trust-chain assumptions.

### Study notes
- Compare this Meson setup with the referenced unit script to map each `TEST_MATCH_SUBTEST` branch.
- Verify how `firmware: 'auto'` is interpreted in the broader test harness for reproducibility.
- Track kernel-version gating around dm-verity keyring support when triaging failures.

