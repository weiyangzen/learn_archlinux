# Research: sources/gaming/wine/dlls/riched32/riched32.spec

Source group: `group-019379-60160380c361`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/riched32/Makefile.in`

**Purpose**
- Defines `riched32.dll` as a lightweight wrapper module build in Wine.

**Important symbols/configuration**
- `MODULE = riched32.dll`
- `IMPORTS = riched20 user32` (hard dependency on RichEdit 2.0 implementation + Win32 UI APIs)
- Version metadata:
  - `VER_FILEDESCRIPTION_STR = "Wrapper Dll for Richedit"`
  - `VER_PRODUCTVERSION = 5,1,2600,0` (XP-era compatibility signaling)
- `SOURCES = richedit.c` (single-source implementation)

**Dependencies**
- Build-time/runtime linkage to `riched20` and `user32`.

**Integration role**
- Positions `riched32` as compatibility shim rather than full editor engine.

**Risks**
- Thin-wrapper architecture means behavior drift if `riched20` internals/class behavior change.
- Very small source surface implies limited functionality in this DLL itself.

**Study notes**
- Treat this DLL as a registration/compat layer; primary RichEdit behavior likely lives in `riched20`.

---

## `sources/gaming/wine/dlls/riched32/riched32.spec`

**Purpose**
- Declares exported entry points for the DLL ABI.

**Important symbols/configuration**
- `2 stdcall -private DllGetVersion (ptr)`

**Dependencies**
- Export contract consumed by callers expecting `riched32`-style version query behavior.

**Integration role**
- Provides compatibility-facing export table; `-private` indicates non-public/internal-use semantics in Wine’s spec conventions.

**Risks**
- Only one declared export here; check whether expected legacy exports are intentionally absent or provided elsewhere.
- Verify where `DllGetVersion` implementation is resolved (local vs generated stub/other object).

**Study notes**
- Spec is intentionally minimal; ABI compatibility appears focused and narrow.

---

## `sources/gaming/wine/dlls/riched32/richedit.c`

**Purpose**
- Implements the wrapper’s runtime behavior: register/unregister a RichEdit class that points to RichEdit 2.0 code.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(richedit)` for trace logging.
- External proc dependency:
  - `extern LRESULT WINAPI RichEdit10ANSIWndProc(...)` from `riched20.dll`.
- `RICHED32_Register()`:
  - Builds `WNDCLASSA` with `CS_DBLCLKS | CS_HREDRAW | CS_VREDRAW | CS_GLOBALCLASS`
  - Sets `lpfnWndProc = RichEdit10ANSIWndProc`
  - Registers class name `RICHEDIT_CLASS10A`
- `DllMain(...)`:
  - On `DLL_PROCESS_ATTACH`: disables thread callbacks, registers class.
  - On `DLL_PROCESS_DETACH`: unregisters class unless process teardown (`lpvReserved`).

**Dependencies**
- Win32 APIs: `RegisterClassA`, `UnregisterClassA`, `LoadCursorA`, `DisableThreadLibraryCalls`.
- Headers: core Win32 + `richedit.h`.
- Functional dependency on `riched20` window procedure.

**Integration role**
- Bridges legacy `riched32` class registration to `riched20` implementation, enabling apps expecting RichEdit 1.0 class naming.

**Risks**
- `RegisterClassA` return value is ignored; duplicate/failed registration is not checked explicitly.
- ANSI-only path (`WNDCLASSA`, `RICHEDIT_CLASS10A`) may limit behavior for Unicode expectations.
- Global class registration/unregistration timing can be sensitive across module lifecycle edge cases.

**Study notes**
- This is compatibility glue, not text engine logic.
- Key behavior to validate in runtime tests: class registration success, class proc dispatch into `riched20`, and detach cleanup behavior.

