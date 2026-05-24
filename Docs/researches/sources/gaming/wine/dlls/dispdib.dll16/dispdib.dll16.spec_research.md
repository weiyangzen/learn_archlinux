# Research: sources/gaming/wine/dlls/dispdib.dll16/dispdib.dll16.spec

Source group: `group-018748-2befeea42ba8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dispdib.dll16/Makefile.in`

- **Purpose**: Build definition for the 16-bit `dispdib` Wine module.
- **Important symbols/config**:
  - `MODULE = dispdib.dll16`: names the produced 16-bit DLL target.
  - `EXTRADLLFLAGS = -m16`: forces 16-bit build mode/toolchain behavior.
  - `SOURCES = dispdib.c`: single C implementation unit.
- **Dependencies**: Relies on Wine’s build system conventions for 16-bit DLLs and spec-driven exports.
- **Integration role**: Connects source + flags so the DLL can be built and linked into Wine’s legacy Win16 subsystem.
- **Risks**:
  - Single-source module with legacy `-m16` path may have low maintenance coverage.
  - Any compiler/toolchain drift in 16-bit support can break build quickly.
- **Study notes**:
  - Verify how Wine’s current build scripts treat `-m16` and whether this target is optional/stub-only in modern builds.
  - Cross-check related Win16 DLLs for common patterns (stubs vs implemented behavior).

## `sources/gaming/wine/dlls/dispdib.dll16/dispdib.c`

- **Purpose**: Intended implementation of Win16 `DisplayDib` API (fullscreen DIB display with VGA takeover semantics).
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(ddraw)`: routes logs to `ddraw` debug channel.
  - `WORD WINAPI DisplayDib(LPBITMAPINFO lpbi, LPSTR lpBits, WORD wFlags)`: exported core API.
  - Function-level docs define expected flags and return codes (`DISPLAYDIB_*`), including mode and lifecycle flags (`BEGIN/END`, `NOWAIT`, etc.).
  - Current body: `FIXME("broken, should be rewritten using ddraw")` then unconditional `DISPLAYDIB_NOERROR`.
- **Dependencies**:
  - Win32/Win16 headers: `windef.h`, `winbase.h`, `wingdi.h`, `wine/wingdi16.h`.
  - Local/public API definitions via `dispdib.h`.
  - Wine debug macros via `wine/debug.h`.
- **Integration role**:
  - Acts as compatibility surface for legacy apps calling `DISPDIB.1`.
  - Presently behaves as a stub, not as documented functionality.
- **Risks**:
  - **Behavioral mismatch**: always returns success while doing nothing.
  - **Silent failure** risk for callers that trust return code.
  - Missing validation paths for documented error returns (`INVALIDDIB`, `INVALIDFORMAT`, etc.).
  - Comment explicitly marks implementation as broken and requiring rewrite.
- **Study notes**:
  - Compare expected Win16 `DisplayDib` semantics against current ddraw/GDI pathways in Wine.
  - Audit whether callers depend on side effects (palette/mode switch/wait) or only success code.
  - If rewriting, define compatibility contract first: real implementation vs explicit `NOTSUPPORTED`.

## `sources/gaming/wine/dlls/dispdib.dll16/dispdib.dll16.spec`

- **Purpose**: Export map for the Win16 DLL entrypoint.
- **Important symbols/config**:
  - `1 pascal -ret16 DisplayDib(ptr ptr word) DisplayDib`
    - Ordinal `1`.
    - `pascal` calling convention (Win16-style ABI).
    - `-ret16` 16-bit return handling.
    - Signature maps two pointers + one word to C symbol `DisplayDib`.
- **Dependencies**:
  - Tied to Wine spec parser/linker and exact ABI contract between 16-bit caller and C implementation.
- **Integration role**:
  - Critical ABI bridge: ensures legacy binaries can resolve `DISPDIB.1` correctly.
- **Risks**:
  - Any mismatch between spec signature and C prototype/calling convention can cause stack/ABI corruption in 16-bit interop.
  - Since implementation is stub-like, ABI works but functional expectations are unmet.
- **Study notes**:
  - Confirm this spec pattern matches other `dll16` exports using `pascal -ret16`.
  - Validate whether ordinal-only or name+ordinal resolution is expected by target apps.

