# Research: sources/gaming/wine/dlls/comm.drv16/comm.drv16.spec

Source group: `group-018548-8890d3d38ef4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/comm.drv16/Makefile.in`

**Purpose**
Defines build metadata for the 16-bit Wine module `comm.drv16`.

**Important symbols/config**
- `MODULE = comm.drv16`: names the produced module.
- `EXTRADLLFLAGS = -m16`: forces 16-bit build mode for this DLL target.

**Dependencies**
- Wine’s DLL build system (implicit from `Makefile.in` conventions).
- A toolchain path capable of producing 16-bit code (`-m16`).

**Integration role**
Acts as the build entry for the legacy communication driver DLL (Win16-facing component).

**Risks**
- 16-bit target requirements can fail on modern toolchains/environments.
- No source/object list shown here, so behavior depends entirely on external/default build wiring.

**Study notes**
- Cross-check how Wine maps `MODULE` + `EXTRADLLFLAGS` in parent make rules.
- Verify which source files are bound to this target in surrounding directory/build includes.

---

## FILE: `sources/gaming/wine/dlls/comm.drv16/comm.drv16.spec`

**Purpose**
Exports the Win16 `comm.drv16` API surface by ordinal, but currently declares nearly all entries as `stub`.

**Important symbols/config**
- Ordinals `1..15, 17..20, 100, 101` are declared.
- Exported names include: `INICOM`, `SETCOM`, `SETQUE`, `RECCOM`, `SNDCOM`, `CTX`, `TRMCOM`, `STACOM`, `CEXTFCN`, `CFLUSH`, `CEVT`, `CEVTGET`, `CSETBRK`, `CCLRBRK`, `GETDCB`, `SUSPENDOPENCOMMPORTS`, `REACTIVATEOPENCOMMPORTS`, `COMMWRITESTRING`, `READCOMMSTRING`, `ENABLENOTIFICATION`.
- `#16 stub WEP` is commented out (not active export in current spec text).
- `101 stub ordinal_only__win31` indicates an ordinal-only Win3.1-specific compatibility hook.

**Dependencies**
- Wine spec/loader mechanism for ordinal export tables.
- Callers expecting Win16 COMM driver entry points by name and/or ordinal.

**Integration role**
Provides ABI-level compatibility scaffolding: functions are visible to legacy software, but behavior is unimplemented due to `stub`.

**Risks**
- Runtime feature gaps: calls will hit stubs (likely returning failure/unimplemented behavior).
- Compatibility-sensitive apps may depend on exact COMM semantics and fail despite exported symbols.
- Commented-out `WEP` at ordinal 16 may reflect deliberate omission or incomplete parity.

**Study notes**
- Identify actual stub behavior in Wine runtime (return codes/logging) to estimate app impact.
- Compare this spec with native Win3.1 COMM expectations and other Wine 16-bit driver specs for parity gaps.

