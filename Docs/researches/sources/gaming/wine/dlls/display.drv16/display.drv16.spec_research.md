# Research: sources/gaming/wine/dlls/display.drv16/display.drv16.spec

Source group: `group-018751-455d0fac17fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/display.drv16/Makefile.in`
- **Purpose**: Build definition for Wine’s 16-bit `display.drv` module.
- **Important symbols/configuration**:
  - `MODULE = display.drv16`
  - `IMPORTS = user32` (links against Win32 user APIs)
  - `EXTRADLLFLAGS = -m16` (forces 16-bit build mode)
  - `SOURCES = display.c display.rc`
- **Dependencies**: Wine build system + `user32` import + source/resource inputs.
- **Integration role**: Declares this compatibility driver as a 16-bit DLL target in the Wine DLL tree.
- **Risks**:
  - Hard dependency on 16-bit toolchain path; fragile in modern-only build setups.
  - Very small source set means behavior is mostly stubs/resources, not full emulation.
- **Study notes**: Confirms this is a compatibility shim, not a feature-complete display driver.

### `sources/gaming/wine/dlls/display.drv16/display.c`
- **Purpose**: Minimal implementation of selected 16-bit DISPLAY driver entry points.
- **Important symbols/configuration**:
  - `CURSORINFO16` (packed 2x `WORD` structure for mouse “mickeys”).
  - `Inquire16` (ordinal 101): returns `sizeof(CURSORINFO16)` and sets both axes to `1`.
  - `DISPLAY_SetCursor` (102): stub (`FIXME`).
  - `MoveCursor16` (103): forwards to Win32 `SetCursorPos`.
  - `CheckCursor16` (104): stub trace.
  - `GetDriverResourceID16` (450): special-cases resource ID `3` -> returns `1`; else echoes queried ID.
  - `UserRepaintDisable16` (500): stub (`FIXME`).
- **Dependencies**:
  - Wine headers: `wine/debug.h`, `windef.h`, `winbase.h`, `wine/winuser16.h`
  - Win32 API: `SetCursorPos`
  - Wine debug channels/macros (`WINE_DEFAULT_DEBUG_CHANNEL`, `FIXME`, `TRACE`)
- **Integration role**: Bridges a small subset of 16-bit USER/DISPLAY expectations into Wine’s 32-bit user subsystem; preserves legacy ordinal contract.
- **Risks**:
  - Many stubs can cause behavioral gaps in legacy apps relying on true driver semantics.
  - `Inquire16` fills fixed values; may not reflect actual device/mouse capabilities.
  - Resource-ID remap logic is narrow and magic-number based.
- **Study notes**: Key behavior is compatibility surface, not rendering. Ordinal mapping in `.spec` is essential to understand callers.

### `sources/gaming/wine/dlls/display.drv16/display.drv16.spec`
- **Purpose**: Defines exported 16-bit DLL ordinals and calling conventions.
- **Important symbols/configuration**:
  - Large ordinal table; most entries are `stub`.
  - Implemented bindings:
    - `101 -> Inquire16`
    - `102 -> DISPLAY_SetCursor`
    - `103 -> MoveCursor16`
    - `104 -> CheckCursor16`
    - `450 -> GetDriverResourceID16`
    - `500 -> UserRepaintDisable16`
  - Notes ATI compatibility ordinals and relocation (`39-41` due to conflicts).
  - Uses `pascal` and `-ret16` where required for 16-bit ABI behavior.
- **Dependencies**: Must match `display.c` symbol names/signatures and legacy ordinal expectations from 16-bit software.
- **Integration role**: ABI contract file; critical glue between binary callers and Wine implementation.
- **Risks**:
  - Ordinal/signature mismatch would break runtime compatibility.
  - Stub-heavy exports may satisfy loading but fail functionally at runtime.
- **Study notes**: This file is the authoritative interface map; inspect it first when debugging missing/incorrect entrypoint behavior.

### `sources/gaming/wine/dlls/display.drv16/display.rc`
- **Purpose**: Supplies driver resources (OEM metrics/colors + icon asset).
- **Important symbols/configuration**:
  - `1 OEMBIN` block with UI metrics and default system colors.
  - `1 ICON oic_hand.ico` embeds a hand icon resource.
  - `@makedep` comment ties resource dependency tracking to `oic_hand.ico`.
- **Dependencies**: Resource compiler + `oic_hand.ico`; consumed via resource lookup (including `GetDriverResourceID16` path).
- **Integration role**: Provides builtin resource payload expected by USER/legacy components, complementing code-side stubs.
- **Risks**:
  - Hardcoded legacy color/metric values may diverge from modern theme behavior.
  - Resource ID collisions/assumptions (notably ID `1`) are compatibility-sensitive.
- **Study notes**: Resource presence is likely more important than sophistication; this supports “driver has better/builtin resource” checks.

### `sources/gaming/wine/dlls/display.drv16/oic_hand.ico`
- **Purpose**: Binary icon resource used by `display.rc` (`ICON` ID 1).
- **Important symbols/configuration**: Icon appears to be 4-bit indexed, classic small-format cursor/hand-era asset (from binary header patterns).
- **Dependencies**: Included by resource script; loaded through standard resource mechanisms.
- **Integration role**: Visual resource completeness for legacy DISPLAY/USER expectations.
- **Risks**:
  - Binary asset integrity issues (corruption/format mismatch) would surface at resource load time.
  - No source-level metadata beyond binary content.
- **Study notes**: Treat as opaque artifact; inspect with icon tooling if visual/content validation is needed.

