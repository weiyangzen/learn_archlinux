# Research: sources/gaming/wine/dlls/strmdll/strmdll.spec

Source group: `group-019494-5ea2276e426d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/strmdll/Makefile.in`

**Purpose**
- Declares build metadata for Wine’s `strmdll` module, producing `strmdll.dll`.
- Signals this DLL is treated as a Wine DLL with native-preference behavior.

**Important symbols / configuration**
- `MODULE = strmdll.dll`: output module name.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: asks Wine loader/build system to prefer a native Windows version when available.
- `VER_PRODUCTVERSION = 4,1,0,3936`: embedded product version tuple.

**Dependencies**
- No direct source/object lists shown in this snippet; dependency resolution is implicit via Wine build system conventions.
- Depends on Wine’s `Makefile.in` infrastructure and DLL build tooling (`winebuild`-related flags).

**Integration role**
- This file is the entry point for how `strmdll` is packaged into Wine’s DLL set.
- `--prefer-native` suggests this module is likely a compatibility placeholder where native override is expected to work better.

**Risks**
- Native-preference may hide incomplete builtin behavior and can create environment-dependent behavior (works only if native DLL is present).
- Version metadata mismatch could affect installers/app compatibility checks if they rely on product version.

**Study notes**
- Follow-up needed in parent Wine build scripts to see how missing implementation is handled at runtime.
- Correlate with `strmdll.spec` to confirm whether builtin exports are mostly stubs (likely low functional completeness).

---

## `sources/gaming/wine/dlls/strmdll/strmdll.spec`

**Purpose**
- Defines exported entry points for `strmdll.dll` in Wine.
- All listed exports are currently declared as `stub`, meaning present in ABI but not implemented.

**Important symbols / configuration**
- Stub exports:
  - `CreateAsfFormatSet`
  - `NSSecurityLibraryInit`
  - `SelectCrabis`
  - `SelectHelper`
  - `SelectMediaStream`

**Dependencies**
- Depends on Wine’s `.spec` export mechanism for DLL ABI exposure.
- No implementation bindings shown here; stubs typically route to Wine’s generic “not implemented” behavior.

**Integration role**
- Provides minimal API surface so applications can resolve symbols at load/link time.
- Works with Makefile’s native-preference strategy: builtin exists for symbol presence, native DLL can replace for real functionality.

**Risks**
- Runtime calls into these stubs will likely fail or degrade feature behavior (media/ASF/security-selection paths appear implicated by names).
- Applications that only check symbol presence may proceed and fail later in harder-to-diagnose code paths.

**Study notes**
- Prioritize tracing call sites for these exports in app compatibility reports.
- If improving builtin support, these five stubs are the concrete implementation backlog starters.

