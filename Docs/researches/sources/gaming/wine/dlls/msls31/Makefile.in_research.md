# Research: sources/gaming/wine/dlls/msls31/Makefile.in

Source group: `group-019115-672adcd8612d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msls31/Makefile.in`

**Purpose**
- Declares a Wine DLL module build target: `msls31.dll`.
- Configures this module to prefer using a native Windows implementation when available.

**Important symbols / configuration**
- `MODULE = msls31.dll`: identifies the produced PE module.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: Wine build/link flag requesting native-first behavior for this DLL.

**Dependencies**
- No explicit source/object dependencies are listed in this file.
- Implicit dependency on Wine’s DLL build system and `winebuild` handling of `-Wb` flags.

**Integration role**
- Acts as minimal build metadata for the `dlls/msls31` component.
- Combined with `msls31.spec`, it defines export surface and runtime preference strategy.

**Risks**
- Native-preference can hide missing/incorrect Wine implementation until native DLL is unavailable.
- Very sparse build file means behavior is mostly controlled elsewhere; debugging requires tracing global Wine build rules.

**Study notes**
- Verify how `--prefer-native` affects load order in current Wine runtime path resolution.
- Cross-check with neighboring DLLs that use the same flag to understand consistency and fallback behavior.


### `sources/gaming/wine/dlls/msls31/msls31.spec`

**Purpose**
- Defines the exported API surface for `msls31.dll` in Wine.
- Every listed export is currently declared as `stub`, meaning unimplemented placeholder entry points.

**Important symbols / configuration**
- `@ stub <FunctionName>` repeated for a large set of `Ls*`, `Lsdn*`, and `Lssb*` exports.
- Function families suggest line layout/text services domains (e.g., create/destroy context/line/subline, query/display/break/compression routines).

**Dependencies**
- Depends on Wine spec-driven export generation tooling.
- Runtime callers (applications/components expecting `msls31`) depend on these exports existing by name/ordinal, even if stubbed.

**Integration role**
- Provides ABI compatibility scaffolding: apps can load/resolve symbols, but functionality is not yet implemented.
- Complements `Makefile.in` to produce a loadable DLL with a complete declared export table.

**Risks**
- Any application actually invoking these functions may fail at runtime due to stubs (typically `stub` warnings / unimplemented behavior).
- Broad unimplemented surface area indicates high compatibility risk for software relying on advanced text layout.
- Potential typo risk in export names (e.g., unusual `LsGetHihLsimethods`, `LsQueryCpPpointSubline`) should be validated against native signatures to avoid mismatched symbol resolution.

**Study notes**
- Prioritize exports by observed call frequency in target apps before implementation.
- Compare export list against native `msls31` docs/headers to confirm naming, casing, and calling conventions.
- Group future implementation by subsystem (`Ls*` core layout, `Lsdn*` node/paragraph flow, `Lssb*` subline buffer queries) for incremental compatibility wins.

