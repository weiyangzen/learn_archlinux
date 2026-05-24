# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/common/QtAppConstants.ets

Source group: `group-014424-f14e72907c82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/ets/common/QtAppConstants.ets`

### Purpose
Defines shared runtime constants for a HarmonyOS Qt template entry layer: native library name and logging identifiers.

### Important symbols / configuration
- `APP_LIBRARY_NAME = 'libwidgettest.so'`
  - Native shared library expected to be loaded/invoked by the app bootstrap.
- `LOG_DOMAIN = 0x0000`
  - Logging domain identifier; currently default/minimal value.
- `LOG_TAG = 'ohosQtTemplate'`
  - Human-readable log tag used to group/filter log output.

### Dependencies
- No imports; standalone constant module.
- Consumed by other ETS/ArkTS modules in the template that perform native loading and logging.

### Integration role
Acts as a single source of truth for app-level constants so template consumers can rename the native `.so` and logging metadata in one place instead of scattering literals.

### Risks
- `APP_LIBRARY_NAME` mismatch with produced native artifact will cause runtime load failures.
- Generic `LOG_DOMAIN` (`0x0000`) may reduce log-domain separation in larger systems.
- Hardcoded template defaults may be shipped unchanged if downstream projects forget to customize.

### Study notes
- Verify where `APP_LIBRARY_NAME` is referenced in startup code (library loader path and ABI packaging).
- Trace log calls using `LOG_TAG`/`LOG_DOMAIN` to confirm expected filtering behavior in HarmonyOS logging tools.
- Check template generation pipeline to see whether these constants are auto-rewritten per project name.

