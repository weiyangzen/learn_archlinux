# Research: sources/gaming/wine/dlls/t2embed/t2embed.spec

Source group: `group-019499-b3ad08063d4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/t2embed/Makefile.in`
- **Purpose**: Build definition for Wine’s `t2embed.dll` module (TrueType embedding API surface).
- **Important configuration/symbols**:
  - `MODULE = t2embed.dll`
  - `IMPORTLIB = t2embed`
  - `IMPORTS = gdi32 advapi32` (graphics/font metrics + registry access)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when available)
  - `SOURCES = main.c` (single implementation unit)
- **Dependencies**: Build-time Wine make system; runtime linkage to `gdi32` and `advapi32`.
- **Integration role**: Minimal shim DLL in Wine’s DLL tree, exporting t2embed API per `.spec` while deferring most behavior to stubs/native fallback.
- **Risks**:
  - `--prefer-native` can create behavior drift across environments (native vs builtin path).
  - Single-source implementation suggests limited feature coverage.
- **Study notes**: Cross-check with `t2embed.spec` to see exported ABI promises vs actual implementation coverage.

### `sources/gaming/wine/dlls/t2embed/main.c`
- **Purpose**: Implements a subset of Microsoft `t2embed` APIs in Wine; mostly stubbed, with real logic for embedding permission queries.
- **Important symbols/behavior**:
  - `TTLoadEmbeddedFont`, `TTEmbedFont`, `TTDeleteEmbeddedFont` return `E_API_NOTIMPL` (stubbed).
  - `TTGetEmbeddingType(HDC, ULONG *status)`:
    - Validates `hDC` and `status`.
    - Uses `GetOutlineTextMetricsW` to read `otmfsType`.
    - Maps low nibble license bits to `EMBED_*` statuses (`INSTALLABLE/EDITABLE/PREVIEWPRINT/NOEMBEDDING`).
    - Falls back to installable on unrecognized flags with warning.
  - `TTIsEmbeddingEnabledForFacename(LPCSTR, BOOL *enabled)`:
    - Defaults `enabled = TRUE`.
    - Reads `HKLM\Software\Microsoft\Shared Tools\t2embed` values (ANSI enumeration via `RegEnumValueA`) and overrides per facename.
  - `TTIsEmbeddingEnabled(HDC, BOOL *enabled)`:
    - Reads face name from `OUTLINETEXTMETRICA` and delegates to `TTIsEmbeddingEnabledForFacename`.
- **Dependencies**:
  - GDI: `GetOutlineTextMetricsA/W`, `OUTLINETEXTMETRIC`.
  - Registry APIs: `RegOpenKeyExW`, `RegEnumValueA`, `RegCloseKey`.
  - Wine runtime/logging: `WINE_DEFAULT_DEBUG_CHANNEL`, `TRACE/FIXME/WARN`.
  - t2embapi constants (`E_*`, `EMBED_*`, `LICENSE_*`).
- **Integration role**: Provides compatibility for apps checking font embedding permissions, even though actual embed/load/delete workflows are unimplemented.
- **Risks**:
  - Mixed ANSI/Unicode registry and facename handling may cause non-ASCII edge-case mismatches.
  - Ignores some return values (`GetOutlineTextMetricsA` second call not checked), possible silent failures.
  - Permission logic depends on registry shape and defaults to enabled if key missing.
  - Stubbed core APIs can break software expecting full embedding pipeline.
- **Study notes**:
  - Compare behavior with native `t2embed.dll` for error-code parity.
  - Validate whether `otmfsType & 0xF` masking fully matches OpenType embedding semantics.
  - Test matrix should include TrueType vs non-TrueType fonts and multilingual facenames.

### `sources/gaming/wine/dlls/t2embed/t2embed.spec`
- **Purpose**: Declares exported functions/ordinals and calling conventions for `t2embed.dll`.
- **Important symbols/configuration**:
  - Real exports mapped to implemented C functions:
    - `TTDeleteEmbeddedFont`, `TTEmbedFont`, `TTGetEmbeddingType`, `TTIsEmbeddingEnabled`, `TTIsEmbeddingEnabledForFacename`, `TTLoadEmbeddedFont`.
  - Many exports declared as `stub` (e.g., `TTCharToUnicode`, `TTGetEmbeddedFontInfo`, `TTEmbedFontEx`, validation APIs).
  - Includes decorated alias exports (`_TT*`) mapped to undecorated implementations for stdcall ABI compatibility.
- **Dependencies**: Wine spec loader/export generation; tight coupling to function signatures in `main.c`.
- **Integration role**: ABI contract surface for Windows applications; enables dynamic linking even when functionality is partial.
- **Risks**:
  - High stub ratio means apps may link successfully then fail at runtime when calling unimplemented APIs.
  - Signature mismatches between spec and C prototypes would cause hard ABI bugs (needs strict sync).
- **Study notes**:
  - Use this file as authoritative coverage list when planning implementation backlog.
  - Validate calling convention/argument width on 32-bit vs 64-bit Wine builds.

