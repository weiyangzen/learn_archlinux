# Research: sources/desktop/qtbase/util/integrity/qt.bod

Source group: `group-017470-80c727e98d8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/util/integrity/qt.bod`

**Purpose**
- Build-system option/command/type definitions for Qt code generators: `moc`, `uic`, and `rcc`.
- Encodes how command-line flags are assembled and how generated artifacts are tracked.

**Important symbols/configuration**
- `CommandOptions`
  - `MOCCommandOptions`
    - `MOCOutput`: `-o`, `delimiter="Space"`, `merge="Replace"`.
    - `MOCDefines`: `-D`, `delimiter="Touching"`, `merge="Concat"`.
    - `MOCIncludes`: `-I`, `delimiter="Touching"`, `merge="Concat"`, `flags={"RELATIVEPATH"}`.
  - `UICommandOptions`
    - `UIOutput`: `-o`, `Space`, `Replace`, `flags={"OUTPUTNAME"}`.
  - `RCCCommandOptions`
    - `RCCOutput`: `-o`, `Space`, `Replace`, `flags={"OUTPUTNAME"}`.
    - `RCCName`: `-name`, `Space`, `Replace`.
- `Commands`
  - `MOCPreprocessor`, `UIPreprocessor`, `RCCPreprocessor` map to `${QT_BUILD_DIR}/bin/{moc,uic,rcc}`.
  - `MOCPreprocessor` includes `"SpecialOptions"` in `options` (defined elsewhere).
- `FileTypes`
  - `MocCPP`, `RCC`, `UI` each produce `outputExtension="time"` and `outputType="SourceFile"`.
  - `extraFiles` declare generated `.cpp` names:
    - `moc_$(OUTPUTNAMEBASE).cpp`
    - `qrc_$(OUTPUTNAMEBASE).cpp`
    - `ui_$(OUTPUTNAMEBASE).cpp`
  - `commandLine` explicitly invokes tool binaries and `$OPTIONS $INPUTFILE`.

**Dependencies**
- Runtime tool dependency on `${QT_BUILD_DIR}/bin/moc`, `uic`, `rcc`.
- Variable/macro dependency on `QT_BUILD_DIR`, `OUTPUTDIR`, `OUTPUTNAMEBASE`, `OPTIONS`, `INPUTFILE`.
- Implicit dependency on external definition of `"SpecialOptions"`.
- Commented reference to `${GHS_TOOLS_DIR}/filechanged` suggests optional post-processing integration.

**Integration role**
- Acts as a translation layer between project metadata and Qt codegen tool invocations.
- Standardizes flag merging behavior and generated-file naming so downstream compilation can consume predictable `.cpp` outputs.
- Likely used by an Integrity/GHS-oriented build flow (based on file path and commented tooling hook).

**Risks**
- Hard dependency on `${QT_BUILD_DIR}` layout; tool relocation breaks commands.
- `Touching` delimiters for `-D`/`-I` require strict formatting; malformed values can silently alter compile behavior.
- `#extensions` are commented out for `RCC`/`UI`; file-type matching may rely on external rules and can be fragile.
- If `extraFiles` naming conventions diverge from actual generator output, incremental/build tracking may desync.

**Study notes**
- Locate where `SpecialOptions` is defined to understand full `moc` invocation surface.
- Confirm how `outputExtension="time"` is consumed (stamp files vs actual source tracking).
- Trace file-type registration path to verify how `.qrc`/`.ui` files are associated when `extensions` are commented.

