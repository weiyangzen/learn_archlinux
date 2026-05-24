# Research: sources/desktop/kwin/src/plugins/eyeonscreen/CMakeLists.txt

Source group: `group-011305-3ab05fe19830`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/eyeonscreen/CMakeLists.txt`

### Purpose
Registers the `eyeonscreen` effect as a **scripted KWin effect** in the build system.

### Important symbols / configuration
- `kwin_add_scripted_effect(eyeonscreen package)`
  - `eyeonscreen`: effect target/name identifier.
  - `package`: likely the subdirectory containing the scripted effect package payload (metadata, script/qml assets), as resolved by KWin’s CMake helper.

### Dependencies
- Relies on KWin’s CMake function `kwin_add_scripted_effect`, which must be defined by KWin’s build modules/macros.
- Implicitly depends on the expected package layout/content under `package` (not shown in this snippet).

### Integration role
- Serves as the build-registration entrypoint for this plugin.
- Connects the effect’s packaged script assets into KWin’s plugin/effect installation flow.

### Risks / maintenance concerns
- Very thin file: errors are mostly structural (wrong effect name or wrong package path).
- If `package` contents or layout drift from what `kwin_add_scripted_effect` expects, build/install/runtime discovery can fail.
- No explicit versioning/options here; behavior is delegated entirely to the helper macro.

### Study notes
- Next file to inspect for real behavior is the `package` directory (metadata + script implementation).
- To understand install location and runtime loading, inspect the definition of `kwin_add_scripted_effect` in KWin’s CMake modules.

