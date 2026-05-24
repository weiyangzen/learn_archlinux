# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/process/QChildProcess.ets

Source group: `group-014426-2468eb4a3689`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/process/QChildProcess.ets`

### Purpose
Defines a HarmonyOS child-process entry class for Qt apps. It bridges HarmonyOS process lifecycle (`ChildProcess`) to native Qt startup by invoking `qpa.runQtChildProcess(...)` when the process starts.

### Important symbols / configuration
- `QChildProcess extends ChildProcess`
  - Hooks into HarmonyOS child process framework.
- `onStart()`
  - Lifecycle callback; logs startup and launches Qt child runtime.
- `qpa.runQtChildProcess({ modules: QtUtils.getModulesMapForQt() })`
  - Core handoff to native layer (`libqohos.so`) with module mapping.
- `LOG_DOMAIN`, `LOG_TAG`
  - Shared logging identifiers from app constants.

### Dependencies
- `@ohos.app.ability.ChildProcess`: HarmonyOS process API base class.
- `@ohos.hilog`: runtime logging.
- `libqohos.so` (imported as `qpa`): native bridge implementing Qt/Harmony integration.
- `QtUtils.getModulesMapForQt()`: provides module map expected by native startup code.
- `QtAppConstants`: centralized logging constants.

### Integration role
This file is a template-level process bootstrap component in the Qt-on-Harmony stack:
- HarmonyOS starts child process -> `onStart()` runs.
- ETS layer logs and prepares module config.
- Native Qt platform abstraction (`qpa`) is invoked to initialize Qt in the child process.
It is likely required wherever Qt functionality needs isolated/process-based execution on HarmonyOS.

### Risks / edge cases
- No error handling around `runQtChildProcess`; failures may crash or fail silently after initial log.
- Assumes `QtUtils.getModulesMapForQt()` returns valid/complete module mappings; bad mapping can break runtime loading.
- Tight coupling to `libqohos.so` API shape; signature drift would fail at runtime.
- Minimal observability: only one info log, no success/failure telemetry.

### Study notes
- Confirm expected schema of `modules` consumed by `runQtChildProcess`.
- Trace `QtUtils.getModulesMapForQt()` to understand module resolution and packaging assumptions.
- Check whether HarmonyOS `ChildProcess` supports additional lifecycle/error callbacks that should be implemented.
- Review native `libqohos.so` startup path for diagnostics and recovery behavior.

