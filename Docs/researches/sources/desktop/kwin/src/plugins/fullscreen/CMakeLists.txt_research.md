# Research: sources/desktop/kwin/src/plugins/fullscreen/CMakeLists.txt

Source group: `group-011324-34d96e52a928`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/fullscreen/CMakeLists.txt`

### Purpose
Registers the `fullscreen` KWin effect as a **scripted effect** in the build system.

### Important symbols / configuration
- `kwin_add_scripted_effect(fullscreen package)`
  - `kwin_add_scripted_effect`: KWin CMake helper/macro (defined elsewhere).
  - `fullscreen`: effect identifier/name.
  - `package`: indicates this effect is packaged as a scripted-effect package (exact semantics depend on macro definition).

### Dependencies
- Build-time dependency on KWin’s CMake infrastructure where `kwin_add_scripted_effect` is defined.
- Implicit dependency on the expected scripted-effect package layout/content for `fullscreen` (not shown in this file).

### Integration role
- Acts as the plugin registration hook for this effect during configure/build.
- Likely ensures install/bundle wiring for the `fullscreen` scripted effect without additional local CMake logic.

### Risks
- If the macro contract changes upstream, this one-line registration may silently break packaging/install behavior.
- Name mismatch (`fullscreen`) vs actual package directory/resources would cause build or runtime loading issues.
- No local validation logic here; correctness is entirely delegated to the macro and surrounding tree layout.

### Study notes
- To understand actual artifact generation and install paths, inspect where `kwin_add_scripted_effect` is implemented.
- Pair this file with the `fullscreen` effect package contents to verify metadata, script entrypoints, and resource structure.

