# Research: sources/gaming/wine/dlls/scarddlg/scarddlg.spec

Source group: `group-019402-825c73270f62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/scarddlg/Makefile.in`

**Purpose**
- Declares a Wine DLL module named `scarddlg.dll` for the Smart Card dialog component.

**Important symbols/configuration**
- `MODULE = scarddlg.dll`: registers the build target as a Wine DLL.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: asks Wine’s build/link wrapper to prefer loading a native (Windows) implementation when available.

**Dependencies**
- No explicit source/object/library dependencies are listed in this file snippet.
- Implicit dependency on Wine build system handling `MODULE` and `EXTRADLLFLAGS`.

**Integration role**
- Acts as minimal build metadata so this DLL is recognized and built/packaged in Wine.
- The `--prefer-native` choice aligns with compatibility strategy when Wine implementation is incomplete.

**Risks**
- Prefer-native can hide missing Wine-side behavior during testing, making regressions less visible.
- If native DLL is absent or mismatched, runtime may fall back to Wine stubs (likely limited functionality).

**Study notes**
- Check sibling build files or parent `dlls/Makefile.in` to see when this module is included.
- Verify how `--prefer-native` affects load order in current Wine version and prefix configuration.

## FILE: `sources/gaming/wine/dlls/scarddlg/scarddlg.spec`

**Purpose**
- Exports the public API surface for `scarddlg.dll`, currently entirely as stubs.

**Important symbols/configuration**
- Exported stub entries:
1. `GetOpenCardNameA`
2. `GetOpenCardNameW`
3. `SCardDlgExtendedError`
4. `SCardUIDlgSelectCardA`
5. `SCardUIDlgSelectCardW`
- `A/W` pairs indicate ANSI/Unicode variants of dialog-related smart-card APIs.

**Dependencies**
- Depends on Wine’s `.spec` mechanism for generating export tables and dispatch glue.
- Functional behavior depends on matching implementations in C sources; here marked as `stub`, so not implemented.

**Integration role**
- Provides binary-level symbol availability so programs can link/load `scarddlg.dll`.
- Even as stubs, helps satisfy import resolution for applications expecting these APIs.

**Risks**
- Calls into these exports will return stub behavior (`not implemented` paths), causing feature failure in apps needing smart-card UI.
- Presence of exports without implementation can create false confidence in compatibility reports unless runtime behavior is tested.

**Study notes**
- Next step is to locate corresponding runtime stub handlers/logging in module sources to confirm exact return codes.
- Compare against Windows `scarddlg` API contract to prioritize which exports need real implementation first.

