# Research: sources/gaming/wine/dlls/iccvid/iccvid_private.h

Source group: `group-018888-d2eaeb233f9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/iccvid/Makefile.in`
- **Purpose:** Build definition for Wine’s Cinepak decoder DLL (`iccvid.dll`).
- **Important symbols/configuration:**
  - `MODULE = iccvid.dll`
  - `IMPORTS = user32`
  - `SOURCES = iccvid.c iccvid.rc`
- **Dependencies:** Wine build system + `user32` import; source and resource files listed.
- **Integration role:** Registers this codec module in Wine’s DLL build graph so VfW can load it.
- **Risks:** Minimal; incorrect source/import listing would break build or runtime loading.
- **Study notes:** Confirms this is a classic VfW-style codec DLL, not a modern DirectShow/Media Foundation component.

## `sources/gaming/wine/dlls/iccvid/iccvid.c`
- **Purpose:** Full implementation of a VfW decompressor driver for Cinepak (`cvid`) frames, exposed via `DriverProc`.
- **Important symbols/configuration:**
  - `ICCVID_MAGIC = mmioFOURCC('c','v','i','d')` for handler/format checks.
  - `MAX_STRIPS = 32` hard cap for strip-based Cinepak decoding state.
  - Core state:
    - `cvid_codebook` (YUV-derived cached RGB entries)
    - `cinepak_info` (per-strip V1/V4 codebooks)
    - `ICCVID_Info` (driver instance, bpp mode, decoder context)
  - Input parsing helpers: `get_byte/get_word/get_long` over global `in_buffer`.
  - Pixel writers per output format:
    - `cvid_v1_*` / `cvid_v4_*` for 15/16/24/32bpp.
  - Decode pipeline:
    - `decode_cinepak_init` -> `decode_cinepak` -> `free_cvinfo`.
  - VfW message handlers:
    - `ICM_DECOMPRESS*_QUERY/BEGIN/END`, `ICM_DECOMPRESS*`, `ICM_GETINFO`.
- **Dependencies:**
  - Win32/VfW headers (`vfw.h`, `wingdi.h`, `winuser.h`, etc.).
  - Wine debug/logging (`WINE_DEFAULT_DEBUG_CHANNEL`, `TRACE/WARN/ERR/FIXME`).
  - Resource IDs from `iccvid_private.h`; strings loaded via `LoadStringW`.
- **Integration role:**
  - Acts as the codec backend when apps use Video for Windows APIs and request Cinepak decode.
  - Negotiates output format (RGB 24 default; supports 15/16/24/32 output).
  - Maintains decoder state across begin/decode/end calls (strip codebooks can persist/update across frames).
- **Risks / edge cases:**
  - **Bounds/robustness:** Parsing relies on `chunk_size` arithmetic and global pointer walking; malformed streams may stress assumptions.
  - **Partial allocation cleanup:** If one strip codebook allocation fails in expansion, function returns without freeing newly allocated pieces in that path.
  - **Legacy mismatch tolerance:** Frame-size mismatch is tolerated (AVI odd-length adjustment), which improves compatibility but may hide corruption.
  - **Confusing mask naming:** `ICCVID_CheckMask` uses parameter names/order (`red, blue, green`) that do not match conventional RGB mask naming; behavior appears intentionally compensated by call-site ordering, but readability/maintenance risk is high.
  - **Thread safety:** Global parser state (`in_buffer`, clip table pointer) implies non-reentrant decode internals.
- **Study notes:**
  - Cinepak chunk IDs are key to understanding flow:
    - `0x2x00` families update codebooks (full or conditional)
    - `0x3000/0x3100/0x3200` emit macroblocks using V1/V4/skip semantics.
  - Output orientation is handled via `get_addr(..., inverted)` and negative/positive row increments.
  - `DriverProc` is the main integration point to map VfW messages into internal decode functions.

## `sources/gaming/wine/dlls/iccvid/iccvid.rc`
- **Purpose:** Resource script providing user-visible codec strings.
- **Important symbols/configuration:**
  - `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`
  - `STRINGTABLE`: `IDS_NAME`, `IDS_DESCRIPTION` as “Cinepak Video codec”.
  - `#pragma makedep po` for translation/dependency tooling.
- **Dependencies:** `iccvid_private.h` for resource IDs.
- **Integration role:** Supplies metadata consumed by `ICCVID_GetInfo` (`LoadStringW`), shown through VfW/driver info surfaces.
- **Risks:** Localization is currently English-default only in this file; missing IDs would degrade info reporting.
- **Study notes:** Resource layer is thin but required for proper codec identification in host tooling.

## `sources/gaming/wine/dlls/iccvid/iccvid.spec`
- **Purpose:** Wine spec export declaration for the DLL entrypoint.
- **Important symbols/configuration:**
  - Exports private stdcall `DriverProc(...)` mapped to `ICCVID_DriverProc`.
- **Dependencies:** Must match implementation signature in `iccvid.c`.
- **Integration role:** Enables loader/driver infrastructure to invoke codec driver procedure.
- **Risks:** Signature/export mismatch would make codec unusable at runtime.
- **Study notes:** Confirms this module is surfaced through the traditional driver procedure contract.

## `sources/gaming/wine/dlls/iccvid/iccvid_private.h`
- **Purpose:** Private shared header for resource IDs and include guard.
- **Important symbols/configuration:**
  - `IDS_NAME 100`
  - `IDS_DESCRIPTION 101`
- **Dependencies:** Includes `windef.h`; consumed by `.rc` and `.c`.
- **Integration role:** Keeps resource ID contract consistent between resource table and runtime string loading.
- **Risks:** ID drift between header and `.rc` would break `LoadStringW` lookups.
- **Study notes:** Small but central glue for metadata path (`ICM_GETINFO`).

