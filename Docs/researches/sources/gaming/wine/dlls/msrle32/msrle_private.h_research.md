# Research: sources/gaming/wine/dlls/msrle32/msrle_private.h

Source group: `group-019121-bb3ebb06a544`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msrle32/Makefile.in`
- **Purpose:** Wine build recipe for `msrle32.dll` (MS-RLE codec driver).
- **Important config:**
  - `MODULE = msrle32.dll`
  - `IMPORTS = winmm user32` (multimedia + UI APIs)
  - `SOURCES = msrle32.c msrle32.rc`
- **Dependencies:** Pulls in Wine DLL build system, links against `winmm` and `user32`.
- **Integration role:** Declares this codec as a separate DLL in Wine’s `dlls` tree with code + resources.
- **Risks/study notes:** Minimal logic risk; correctness is mostly “are imports/source list aligned with code usage”.

### `sources/gaming/wine/dlls/msrle32/msrle32.c`
- **Purpose:** Full implementation of Wine’s MS-RLE Video for Windows codec/driver: open/close/info, compress/decompress query/begin/end, frame encode/decode, and `DriverProc` dispatch.
- **Important symbols/configuration:**
  - Driver entry: `MSRLE32_DriverProc`, plus `DllMain`.
  - Session state: `CodecInfo` (`bCompress`, `bDecompress`, previous/current frame buffers, `palette_map`, `fccHandler`).
  - Format guards: `isSupportedDIB`, `isSupportedMRLE`.
  - Encode paths: `MSRLE32_CompressRLE4`, `MSRLE32_CompressRLE8` and line helpers.
  - Decode paths: `MSRLE32_DecompressRLE4`, `MSRLE32_DecompressRLE8`.
  - Internal transform: `computeInternalFrame` converts source indexed pixels into intensity-based internal frame (`WORD` per pixel) for run/delta decisions.
  - FourCC normalization in `Open`: accepts `RLE `, `RLE4`, `RLE8`, `MRLE`, and lowercase `'mrle'`.
  - Quality/keyframe behavior in `Compress`: retries up to 3 times, may force keyframe if delta too large for `dwFrameSize`.
- **Dependencies:**
  - Win32/VfW stack: `vfw.h`, driver messages (`DRV_*`, `ICM_*`), `ICCOMPRESS`, `ICDECOMPRESS`, `ICINFO`.
  - Memory APIs: `LocalAlloc/LocalFree`, `GlobalAlloc/GlobalLock/GlobalFree`.
  - UI/resources: `LoadStringW`, `MessageBoxW`.
  - Wine infra: `WINE_DEFAULT_DEBUG_CHANNEL`, `TRACE/WARN/FIXME`.
- **Integration role:** Implements the codec DLL’s operational core used by Video for Windows clients inside Wine.
- **Risks:**
  - **Input safety:** RLE decode loops terminate on EOI markers, but functions do not receive compressed-buffer length; malformed streams risk out-of-bounds reads.
  - **Stubbed/partial behavior:** `ICM_DECOMPRESS_SET_PALETTE` unsupported; several `FIXME` branches (jump-cost heuristics, backward-frame path marked “untested”).
  - **Assumption-heavy internals:** Many `assert`s enforce invariants; release behavior depends on runtime checks that are not always comprehensive.
  - **State coupling:** Same `palette_map` field reused for compress/decompress modes; guarded by mutual exclusion checks, but shared-state errors are possible if message flow is unexpected.
- **Study notes:**
  - Start with `MSRLE32_DriverProc` to map message-to-function flow.
  - For codec behavior, read `CompressBegin`/`Compress` and `DecompressBegin`/`Decompress` as lifecycle pairs.
  - Delta-frame logic is concentrated in `MSRLE32_CompressRLE{4,8}` jump/skip handling.
  - Parser correctness focus: `MSRLE32_DecompressRLE{4,8}` absolute/coded/skip branch handling.

### `sources/gaming/wine/dlls/msrle32/msrle32.rc`
- **Purpose:** English string resources for codec name/description/about dialog text.
- **Important symbols/configuration:** `IDS_NAME`, `IDS_DESCRIPTION`, `IDS_ABOUT`; `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`.
- **Dependencies:** Includes `msrle_private.h` for resource IDs; consumed by `LoadStringW` calls in C.
- **Integration role:** Supplies user-visible metadata for `ICM_GETINFO` and `ICM_ABOUT`.
- **Risks/study notes:** Low risk; ensure ID consistency with header and expected UI text semantics.

### `sources/gaming/wine/dlls/msrle32/msrle32.spec`
- **Purpose:** Wine spec export declaration for the DLL’s callable entrypoint.
- **Important symbols/configuration:** Exports `DriverProc` as `-private`, implemented by `MSRLE32_DriverProc`.
- **Dependencies:** Tied directly to function signature/ABI in `msrle32.c`.
- **Integration role:** Enables loader/driver-manager dispatch into codec message handler.
- **Risks/study notes:** ABI mismatch risk if signature changes in C without spec update.

### `sources/gaming/wine/dlls/msrle32/msrle_private.h`
- **Purpose:** Shared private definitions for MS-RLE implementation and resources.
- **Important symbols/configuration:**
  - Resource IDs: `IDS_NAME`, `IDS_DESCRIPTION`, `IDS_ABOUT`.
  - Codec defaults/constants: `MSRLE32_DEFAULTQUALITY`, FOURCC constants (`RLE `, `RLE4`, `RLE8`, `MRLE`).
  - Bitmap stride macros: `WIDTHBYTES`, `DIBWIDTHBYTES`.
  - Core state struct: `CodecInfo`.
  - Type alias: `LPCBITMAPINFOHEADER`.
- **Dependencies:** Win32 multimedia/graphics headers (`mmsystem.h`, `wingdi.h`, `vfw.h`, etc.).
- **Integration role:** Contract layer between C implementation and resource/spec definitions.
- **Risks/study notes:**
  - `WIDTHBYTES` macro uses `WORD` casts; large dimensions could truncate in intermediate arithmetic.
  - `CodecInfo.palette_map` is untyped byte storage used in multiple pixel formats, so caller discipline is required.

