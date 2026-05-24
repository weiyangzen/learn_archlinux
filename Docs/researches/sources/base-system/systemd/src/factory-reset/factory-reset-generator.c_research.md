# Research: sources/base-system/systemd/src/factory-reset/factory-reset-generator.c

Source group: `group-008636-01134c6dab53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/factory-reset/factory-reset-generator.c`
- **Purpose**: Early-boot systemd generator that conditionally pulls `factory-reset-now.target` into the boot transaction when factory reset mode is active.
- **Important symbols/config**:
  - `run(dest, dest_early, dest_late)`: generator entry point.
  - `factory_reset_mode()`: decides current mode (from kernel cmdline / EFI state, per comment and helper API).
  - `FACTORY_RESET_ON`: only state that triggers action.
  - `generator_add_symlink(dest_early, SPECIAL_BASIC_TARGET, "wants", "factory-reset-now.target")`: installs wants-link under `basic.target`.
  - `DEFINE_MAIN_GENERATOR_FUNCTION(run)`: wires into generator framework.
- **Dependencies**:
  - Internal systemd helpers: `factory-reset.h`, `generator.h`, `special.h`, `log.h`.
- **Integration role**:
  - Runs during generator phase, affects unit graph before normal boot.
  - Uses `basic.target` to include factory-reset flow in regular boots while excluding rescue/emergency paths (explicit design in comment).
- **Risks / edge cases**:
  - Any mis-detection in `factory_reset_mode()` could inject or skip reset target incorrectly.
  - Failures in mode detection are hard-fail (`log_error_errno` + return error), which can affect generator behavior.
- **Study notes**:
  - Confirm where `factory-reset-now.target` is defined and what ordering/dependencies it has.
  - Trace `factory_reset_mode()` implementation to understand precedence between cmdline and EFI variable.

---

### `sources/base-system/systemd/src/factory-reset/factory-reset-tool.c`
- **Purpose**: CLI + Varlink service for querying and controlling factory-reset lifecycle (`status`, `request`, `cancel`, `complete`).
- **Important symbols/config**:
  - Global flags: `arg_retrigger`, `arg_quiet`, `arg_varlink`.
  - `parse_argv()`: handles `--retrigger`, `-q/--quiet`, and auto-detects Varlink invocation via `sd_varlink_invocation(...)`.
  - Verbs:
    - `verb_status`: prints mode; maps selected modes to nonzero exit codes (`ON` => 10, `PENDING` => 11).
    - `verb_request`: requires non-`ON`, EFI boot, valid `os-release ID`; writes JSON payload into EFI variable `FactoryResetRequest`.
    - `verb_cancel`: only meaningful in `PENDING`; removes EFI variable.
    - `verb_complete`: valid when `ON`; removes EFI variable (best-effort), touches `/run/systemd/factory-reset-complete`, optional block-device retrigger.
  - `retrigger_block_devices()`: uses udev enumerator + `SD_DEVICE_CHANGE` trigger for `block` subsystem.
  - Varlink methods:
    - `GetFactoryResetMode`
    - `CanRequestFactoryReset` (reports EFI support).
- **Dependencies**:
  - EFI + boot metadata: `efivars.h`, `os-util.h`, `sd-id128`.
  - JSON/Varlink stack: `sd-json.h`, `sd-varlink.h`, generated interface header.
  - udev/device APIs: `device-util.h`, `udev-util.h`.
  - systemd utility layers: options/verbs/logging/table/output helpers.
- **Integration role**:
  - User/admin-facing control plane for setting/removing reset request state persisted in EFI.
  - Complements generator/runtime mode detection by creating or clearing request signal.
  - Exposes same state over Varlink for programmatic consumers.
- **Risks / edge cases**:
  - Non-EFI boots are intentionally unsupported for request/cancel; callers must handle `EOPNOTSUPP`/`ENOTRECOVERABLE` paths.
  - Exit-code contract (`10`, `11`) is nonstandard and easy for callers to miss.
  - `verb_complete` considers variable removal failures non-fatal (warn/debug), so stale EFI state risk depends on downstream mode logic.
  - Retrigger loop tolerates disappearing devices; behavior is best-effort and may miss transient device topology changes.
- **Study notes**:
  - Verify exact `FactoryResetMode` state machine in `factory-reset.h/.c` (especially meaning of `UNSPECIFIED`, `COMPLETE`, `PENDING`).
  - Check consumers of Varlink interface and whether they depend on textual mode values.
  - Inspect boot flow that reads `/run/systemd/factory-reset-complete`.

---

### `sources/base-system/systemd/src/factory-reset/meson.build`
- **Purpose**: Build wiring for factory-reset components.
- **Important symbols/config**:
  - Adds two executables via templates:
    - `systemd-factory-reset` from `factory-reset-tool.c` (libexec template).
    - `systemd-factory-reset-generator` from `factory-reset-generator.c` (generator template).
- **Dependencies**:
  - Relies on higher-level Meson variables/templates (`libexec_template`, `generator_template`, `executables`) defined elsewhere.
- **Integration role**:
  - Ensures both runtime tool and boot generator are produced and installed in expected systemd locations.
- **Risks / edge cases**:
  - Template-level install paths/flags are out of file scope; misconfiguration there can break discoverability/runtime behavior.
- **Study notes**:
  - Review root `meson.build` template definitions to confirm install dirs and feature gating for these binaries.

