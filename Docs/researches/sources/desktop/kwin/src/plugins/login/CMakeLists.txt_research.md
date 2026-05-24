# Research: sources/desktop/kwin/src/plugins/login/CMakeLists.txt

Source group: `group-011344-fb6d434f790e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/login/CMakeLists.txt`

### Purpose
Declares the KWin `login` plugin as a **scripted effect** build/install target via:
`kwin_add_scripted_effect(login package)`.

### Important symbols / configuration
- `kwin_add_scripted_effect(...)`: KWin CMake helper macro (defined elsewhere in KWin’s build system).
- `login`: effect/plugin identifier (target name and logical effect name).
- `package`: likely points to the scripted effect package directory/content to bundle/install.

### Dependencies
- Depends on KWin’s CMake infrastructure providing `kwin_add_scripted_effect`.
- Implicit dependency on valid scripted-effect package assets/metadata under the expected `package` path/layout.

### Integration role
- This file is the registration hook that includes the login effect in the overall KWin plugin/effects build.
- Without this line, the login scripted effect would not be built/packaged through the normal KWin effect pipeline.

### Risks / fragility
- If `package` content is missing or malformed, configure/build/install may fail or produce a non-loadable effect.
- Renaming `login` or moving package files without matching updates can break discovery/loading.
- Minimal file means behavior is almost entirely delegated to macro internals; troubleshooting requires checking shared build macros and package metadata.

### Study notes
- Next high-value references: definition of `kwin_add_scripted_effect` and the local `package` directory contents (`metadata`, scripts, QML/JS assets).
- To understand runtime behavior, inspect the effect package itself rather than this CMake file, since this file only wires build integration.

