# Research: sources/gaming/wine/dlls/sfc/Makefile.in

Source group: `group-019429-25d3e4b9463b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/sfc/Makefile.in`
**Purpose**
- Declares Wine build metadata for `sfc.dll` (System File Checker-related DLL surface).

**Important symbols/config**
- `MODULE = sfc.dll`: output module name.
- `IMPORTLIB = sfc`: generates import library name.
- `EXTRADLLFLAGS = -Wb,--data-only -Wb,--prefer-native`:
  - `--data-only` suggests no normal code sections are expected from this DLL build unit.
  - `--prefer-native` indicates native DLL preference behavior in Wine loader policy.
- `SOURCES = sfc.spec`: export table is driven only by the spec file.

**Dependencies**
- Wine build system (`Makefile.in` conventions + `winebuild` flags).
- `sfc.spec` as the sole source of exported API definitions.

**Integration role**
- Acts as a thin export-definition module rather than a full local implementation unit.
- Pairs with implementation targets referenced in the spec (`sfc_os.*`).

**Risks**
- Export behavior is highly dependent on spec correctness (signatures/ordinals).
- Data-only/native-preference configuration can hide missing fallback behavior in Wine-side implementations.

**Study notes**
- Confirm how `--data-only` + `sfc.spec` are handled in this tree’s Wine build version.
- Trace where `sfc_os.*` functions are actually implemented and loaded.

---

### `sources/gaming/wine/dlls/sfc/sfc.spec`
**Purpose**
- Defines exported functions/ordinals for `sfc.dll`, mostly forwarded/mapped to `sfc_os` entry points.

**Important symbols/config**
- Ordinal exports `1..9` map to `sfc_os.Sfc*` / `sfc_os.Sfp*` internal names.
- Named exports include:
  - `SRSetRestorePoint`, `SRSetRestorePointA`, `SRSetRestorePointW`
  - `SfcGetNextProtectedFile`
  - `SfcIsFileProtected`
  - `SfcIsKeyProtected`
  - `SfpVerifyFile`
- Calling convention: `stdcall`.
- Parameter signatures use Wine spec types (`ptr`, `long`, `wstr`, `str`).

**Dependencies**
- Requires `sfc_os` module/symbol provider for all mapped targets.
- Depends on callers expecting Windows-compatible SFC/System Restore API contracts.

**Integration role**
- Compatibility boundary for apps/installers querying file protection, catalogs, and restore-point operations.
- Preserves both ordinal and named export surfaces, which matters for binary compatibility.

**Risks**
- Signature or calling-convention mismatch would cause hard ABI failures.
- Ordinal mapping errors are high-impact for binaries importing by ordinal.
- `SRSetRestorePoint` aliasing to `...A` is explicit; behavior must match expected ANSI/Unicode routing in callers.

**Study notes**
- Verify each mapped `sfc_os.*` target exists and matches declared signature.
- Check whether return codes/LastError semantics are covered by tests.
- Compare exported set against target Windows versions if compatibility gaps are suspected.

