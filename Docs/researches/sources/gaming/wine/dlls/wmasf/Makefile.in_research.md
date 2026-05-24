# Research: sources/gaming/wine/dlls/wmasf/Makefile.in

Source group: `group-019816-26ec8049a7b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wmasf/Makefile.in`

### Purpose
Build metadata for Wine’s `wmasf.dll` module (Windows Media ASF-related DLL).

### Important symbols / configuration
- `MODULE = wmasf.dll`
  - Declares the PE module name produced by Wine’s build system.
- `EXTRADLLFLAGS = -Wb,--prefer-native`
  - Marks this builtin DLL as “prefer native” at load time (Wine should favor a real/native Windows `wmasf.dll` if present).

### Dependencies
- No source files or link deps are declared here; this file relies on Wine’s common DLL build infrastructure and the `.spec` export definition.

### Integration role
- Registers `wmasf` as a loadable Wine DLL target.
- Pairs with `wmasf.spec` to expose the expected export table, even if functionality is not implemented.

### Risks
- With `--prefer-native`, behavior varies by environment (native DLL available vs not), which can complicate reproducibility/debugging.
- If native DLL is absent, callers hit Wine’s builtin stub exports (likely runtime failures for real ASF workflows).

### Study notes
- Check neighboring Wine multimedia modules for patterns (`dlls/*` with similar flags).
- Confirm loader behavior in `winebuild`/loader docs around `--prefer-native` when triaging app compatibility.


## `sources/gaming/wine/dlls/wmasf/wmasf.spec`

### Purpose
Defines the exported API surface of `wmasf.dll` for Wine compatibility.

### Important symbols / configuration
- All entries are `@ stub ...` (e.g., `ASFCreateLibrary`, `ASFGetHeaderObject`, `ASFCreateIndexMaker`, time-conversion helpers).
- No ordinal pinning or implementation bindings shown; each export is declared but unimplemented.

### Dependencies
- Depends on Wine’s spec/loader mechanism to publish these names.
- No direct code dependencies visible in this file because all exports are stubs.

### Integration role
- Allows applications to resolve `wmasf` symbols during load/link phases.
- Acts as a compatibility placeholder until real implementations exist (or native DLL is used due to prefer-native policy).

### Risks
- Any runtime call into these exports will likely return “not implemented” behavior, causing feature breakage in ASF parsing/indexing/stream-selection paths.
- Broad stub surface suggests many potential silent compatibility gaps for media apps.

### Study notes
- Group exports by function domain for implementation planning:
  - Object creation/parsing (`ASFCreate*`, `ASFReadHeader*`, `ASFFind*`)
  - Time/presentation conversion (`ASF*Time*`, `ASFPres*`, `ASFSend*`)
  - Indexing/bitrate/stream control (`ASFCreateIndexMaker*`, `ASFCreateBitrateTracker`, `ASFCreateStreamSelector`)
- Cross-reference native `wmasf` behavior/docs to prioritize high-impact APIs first.

