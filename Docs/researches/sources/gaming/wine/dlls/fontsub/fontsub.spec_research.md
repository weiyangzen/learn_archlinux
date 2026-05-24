# Research: sources/gaming/wine/dlls/fontsub/fontsub.spec

Source group: `group-018833-27858eec28e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/fontsub/Makefile.in`

**Purpose**
- Defines build metadata for Wine’s `fontsub.dll` module.

**Important symbols/configuration**
- `MODULE = fontsub.dll`: names the produced DLL.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: marks this DLL to prefer native implementation when available.
- `SOURCES = main.c`: only one compilation unit is included.

**Dependencies**
- Build-system level dependency on Wine’s DLL build tooling and `main.c`.

**Integration role**
- Wires this DLL into Wine’s build graph as a minimal module with one source file and native-preference behavior.

**Risks**
- Native preference can hide/avoid builtin behavior during runtime testing, making builtin regressions less visible unless explicitly forced.
- Single-source module means all functionality concentration in `main.c`.

**Study notes**
- Confirm how `--prefer-native` interacts with app compatibility and test coverage for builtin `fontsub`.
- Track whether additional sources are expected as stubs get implemented.

---

## FILE: `sources/gaming/wine/dlls/fontsub/fontsub.spec`

**Purpose**
- Declares exported entry points and calling conventions for `fontsub.dll`.

**Important symbols/configuration**
- `CreateFontPackage` exported as `cdecl` with full parameter signature.
- `MergeFontPackage` declared as `stub` (unimplemented placeholder).

**Dependencies**
- ABI contract depends on callers expecting Windows-compatible export names/signatures.
- Tied to implementation in `main.c` for `CreateFontPackage`.

**Integration role**
- Provides DLL export table used by Wine loader and client code linking to `fontsub` APIs.

**Risks**
- `MergeFontPackage` being a stub may break applications needing that path.
- Any signature mismatch between `.spec` and C implementation would be ABI-critical.

**Study notes**
- Verify `CreateFontPackage` prototype consistency with headers and native behavior expectations.
- Identify if any tests cover `MergeFontPackage` fallback/error behavior.

---

## FILE: `sources/gaming/wine/dlls/fontsub/main.c`

**Purpose**
- Implements `CreateFontPackage` for Wine’s `fontsub.dll`; currently mostly stubbed with a narrow functional path.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(fontsub)`: enables categorized debug logging.
- `CreateFontPackage(...)`: main exported function.
- Uses `FIXME` log to mark stub status.
- Behavior gate: only accepts `format == TTFCFP_SUBSET`; otherwise returns `ERR_GENERIC`.
- Memory lifecycle via callback parameters: `CFP_ALLOCPROC`, `CFP_REALLOCPROC`, `CFP_FREEPROC` (only `allocproc` used here).
- Return/error codes used: `NO_ERROR`, `ERR_GENERIC`, `ERR_MEM`.

**Dependencies**
- Headers: `windef.h`, `winbase.h`, `fontsub.h`, `wine/debug.h`.
- Runtime dependence on caller-provided allocator callback (`allocproc`).
- Uses `memcpy` for byte copy from `src` to allocated `dest`.

**Integration role**
- Serves as builtin fallback implementation for font package creation when native is unavailable/unused.
- Current implementation effectively performs pass-through copy for subset format, enabling minimal compatibility.

**Risks**
- No validation for several pointers (`dest`, `dest_len`, `written`, `src`, `allocproc`) before dereference/use.
- `reallocproc`, `freeproc`, `reserved`, and most semantic parameters are ignored, so behavior diverges from full API expectations.
- Returns generic error for non-subset formats, likely insufficient for apps expecting broader support.
- Stub-level implementation may mask functional gaps behind successful no-op copy behavior.

**Study notes**
- Compare expected Windows `CreateFontPackage` semantics against this pass-through path.
- Add/inspect tests for null/invalid inputs and non-`TTFCFP_SUBSET` formats.
- Evaluate whether callback usage should include `freeproc` on failure paths for stricter contract handling.

