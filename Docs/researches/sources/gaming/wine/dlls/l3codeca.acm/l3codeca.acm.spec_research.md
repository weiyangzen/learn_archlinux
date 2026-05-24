# Research: sources/gaming/wine/dlls/l3codeca.acm/l3codeca.acm.spec

Source group: `group-018979-af8640104881`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/l3codeca.acm/Makefile.in`
- **Purpose**: Build script for Wine ACM codec module `l3codeca.acm` (MP3 decode path).
- **Important config/symbols**:
  - `MODULE = l3codeca.acm`
  - `SOURCES = mpegl3.c` (single implementation unit)
  - `IMPORTS = $(MPG123_PE_LIBS) winmm user32 kernelbase`
  - `EXTRAINCL = $(MPG123_PE_CFLAGS)`
  - `EXTRADEFS = -DMPG123_NO_LARGENAME`
- **Dependencies**:
  - External: `mpg123` (via PE libs/CFLAGS).
  - Wine/Win32 runtime libs: `winmm`, `user32`, `kernelbase`.
- **Integration role**: Declares link/import surface needed for ACM driver entrypoint implementation in `mpegl3.c`.
- **Risks**:
  - Build/runtime behavior tightly depends on `mpg123` ABI and the `MPG123_NO_LARGENAME` define.
  - Missing/incorrect `$(MPG123_PE_*)` values would break build or runtime decoding.
- **Study notes**:
  - Start dependency tracing from `MPG123_PE_LIBS/CFLAGS` definitions in Wine’s higher-level build config.
  - Verify why `MPG123_NO_LARGENAME` is required (symbol naming compatibility).

### `sources/gaming/wine/dlls/l3codeca.acm/l3codeca.acm.spec`
- **Purpose**: Export table for the ACM module.
- **Important config/symbols**:
  - Exports only one private stdcall entry: `DriverProc -> MPEG3_DriverProc`.
- **Dependencies**:
  - Depends on `MPEG3_DriverProc` symbol implemented in `mpegl3.c`.
- **Integration role**: Connects Wine driver loader/ACM dispatcher to this codec implementation.
- **Risks**:
  - Signature mismatch here would break message dispatch at runtime.
- **Study notes**:
  - Confirm calling convention and parameter widths match Wine driver ABI expectations.

### `sources/gaming/wine/dlls/l3codeca.acm/mpegl3.c`
- **Purpose**: ACM audio codec driver implementing MP3/MPEG decode-to-PCM using `mpg123`.
- **Important symbols/configuration**:
  - Format catalogs: `PCM_Formats[]`, `MPEG3_Formats[]`.
  - Format resolver: `MPEG3_GetFormatIndex()`.
  - Driver lifecycle: `MPEG3_drvOpen()`/`MPEG3_drvClose()` (`mpg123_init/exit`).
  - Stream lifecycle: `MPEG3_StreamOpen()`/`MPEG3_StreamClose()`.
  - Decode core: `mp3_horse()` + `MPEG3_StreamConvert()`.
  - Capability/ACM query handlers:
    - `MPEG3_DriverDetails`
    - `MPEG3_FormatTagDetails`
    - `MPEG3_FormatDetails`
    - `MPEG3_FormatSuggest`
    - `MPEG3_StreamSize`
  - Main dispatcher/export: `MPEG3_DriverProc()`.
  - Special mpg123 behavior: sets `MPG123_IGNORE_INFOFRAME` to avoid seek requests on feed-based decoding.
- **Dependencies**:
  - `mpg123` API (`new/open_feed/feed/read/feedseek/getformat/param/close/delete`).
  - Win32 multimedia/ACM headers (`msacm.h`, `msacmdrv.h`, `mmreg.h`, etc.).
  - Wine debug infra (`WINE_DEFAULT_DEBUG_CHANNEL(mpeg3)`).
- **Integration role**:
  - Acts as a Wine ACM codec driver handling ACMDM messages for format negotiation, buffer sizing, and streaming conversion.
  - Supports decode workflow (`MPEG/MPEGLAYER3 -> PCM`), not encoding.
- **Risks / behavior gaps**:
  - `MPEG3_StreamOpen()` does not check `mpg123_new()` failure before use.
  - Global `mpg123_init/exit` on driver open/close may be sensitive to lifetime/reference ordering if multiple opens occur.
  - `MPEG3_StreamSize()` still contains PCM->MPEG sizing logic although encoding is rejected elsewhere; potential confusion/legacy inconsistency.
  - Narrow supported output: destination must be PCM 16-bit with same sample rate/channels as source.
  - Error paths in decode mostly zero lengths and continue returning `MMSYSERR_NOERROR`; callers must inspect used lengths.
- **Study notes**:
  - Message routing in `MPEG3_DriverProc()` is the best map of supported ACM operations.
  - For compatibility debugging, focus on:
    1. `MPEG3_StreamOpen()` validation gates.
    2. `mp3_horse()` handling of `MPG123_NEW_FORMAT` and `MPG123_NEED_MORE`.
    3. `MPEG3_FormatSuggest()` refusal of encode direction.
  - Historical bug context is embedded in comment around `MPG123_IGNORE_INFOFRAME` (LAME/XING seek behavior).

