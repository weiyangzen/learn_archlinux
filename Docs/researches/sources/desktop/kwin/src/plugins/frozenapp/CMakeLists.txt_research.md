# Research: sources/desktop/kwin/src/plugins/frozenapp/CMakeLists.txt

Source group: `group-011321-7e090b15c77a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/frozenapp/CMakeLists.txt`

**Purpose**
- Registers the `frozenapp` KWin scripted effect with the build system via `kwin_add_scripted_effect(...)`.

**Important symbols / configuration**
- `kwin_add_scripted_effect(frozenapp package)`
  - `frozenapp`: effect target/name.
  - `package`: likely the effect payload directory or package root consumed by KWin’s scripted-effect install/build macro.

**Dependencies**
- Depends on KWin’s CMake macro `kwin_add_scripted_effect` being available from the parent build context.
- Implicitly depends on expected package contents/layout for scripted effects (not shown in this snippet).

**Integration role**
- Acts as the plugin’s build-entry hook: without this line, the `frozenapp` scripted effect would not be added/installed as part of KWin plugin builds.

**Risks / gotchas**
- Very thin file: correctness is entirely tied to naming and directory conventions enforced by `kwin_add_scripted_effect`.
- Renaming `frozenapp` or moving package assets without matching updates can silently break effect discovery/build.
- No local validation/options here; behavior is opaque unless the macro definition is inspected.

**Study notes**
- Next high-value check is the definition of `kwin_add_scripted_effect` in KWin’s CMake modules to confirm:
  - required `package` structure,
  - install destination,
  - runtime metadata expectations (e.g., manifest keys, script entrypoint).

