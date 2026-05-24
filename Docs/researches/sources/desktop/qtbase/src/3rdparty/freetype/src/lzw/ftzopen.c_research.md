# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/lzw/ftzopen.c

Source group: `group-013931-5588f982dae1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/lzw/ftlzw.c`

**Purpose**
Implements FreeType’s `.Z`-compressed stream adapter (`FT_Stream_OpenLZW`) so clients can read compressed font data (notably compressed PCF) through normal `FT_Stream` callbacks.

**Important symbols / configuration**
- `FT_CONFIG_OPTION_USE_LZW`: compile-time gate; without it, `FT_Stream_OpenLZW` returns `Unimplemented_Feature`.
- `FT_LZWFileRec`: wrapper state tying source stream, exposed stream, decompressor state, and a 4 KiB output buffer.
- `FT_Stream_OpenLZW`, `ft_lzw_stream_io`, `ft_lzw_stream_close`: integration entrypoints with FreeType stream API.
- `ft_lzw_check_header`: validates `.Z` magic bytes `0x1F 0x9D`.
- Includes `ftzopen.c` directly to compile decompressor implementation into this module.

**Dependencies**
- FreeType internals: `ftmemory.h`, `ftstream.h`, `ftdebug.h`, error module plumbing (`ftmoderr.h`, `fterrors.h`).
- LZW core API declared in `ftzopen.h` (`ft_lzwstate_*` functions).

**Integration role**
- Acts as the boundary layer between random-access stream consumers and a stateful forward LZW decoder.
- Supports seeking by replay/reset strategy: backward seeks may trigger full decompressor reset and re-skip.

**Risks / edge cases**
- `ft_lzw_file_reset` returns `error` without guaranteed initialization if `FT_STREAM_SEEK(0)` fails; this is a correctness risk.
- Reported `stream->size = 0x7FFFFFFF` is synthetic; consumers relying on real size must not trust it.
- Random backward seeks are expensive due to reset+redecode behavior.
- `ft_lzw_file_fill_output` maps zero decoded bytes to `Invalid_Stream_Operation`; EOF/error distinction is coarse.

**Study notes**
- Compare logic with `src/gzip/ftgzip.c` for shared stream-wrapper patterns.
- Trace read path: `ft_lzw_stream_io` → `ft_lzw_file_io` → `ft_lzwstate_io` for debugging data flow.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/lzw/ftzopen.c`

**Purpose**
Contains the actual LZW decompressor state machine used by `ftlzw.c`, including bitstream parsing, dictionary growth, and output stack unwinding.

**Important symbols / configuration**
- `ft_lzwstate_io`: core decode pump with phases `START`, `CODE`, `STACK`, `EOF`.
- `ft_lzwstate_get_code`: variable-width code extraction from packed bit buffer.
- `ft_lzwstate_refill`: refills bit buffer from source stream; updates EOF/bit-window metadata.
- `ft_lzwstate_prefix_grow`, `ft_lzwstate_stack_grow`: dynamic memory growth for dictionary and decode stack.
- Handles LZW control/data constants from header: `LZW_CLEAR`, `LZW_FIRST`, `LZW_INIT_BITS`, `LZW_MAX_BITS`.

**Dependencies**
- `ftzopen.h` state definitions and constants.
- FreeType memory/stream helpers (`FT_QREALLOC`, `FT_REALLOC_MULT`, `FT_Stream_TryRead`, `FT_Stream_Seek`, `FT_MEM_*`).

**Integration role**
- Pure decompression engine called repeatedly by wrapper layer; supports both data copy (`buffer != NULL`) and skip mode (`buffer == NULL`).
- Maintains persistent decode state across partial output requests for stream-like behavior.

**Risks / edge cases**
- Refilling with `state->num_bits` bytes is unusual (commented `/* WHY? */`), so this area is fragile and worth regression scrutiny.
- Corrupt-stream handling generally collapses to phase `EOF`; error specificity is limited.
- Dynamic growth paths are safety-critical; allocation failures force early EOF semantics.
- Special-case `KwKwKwK` handling is present; malformed code boundaries remain a classic LZW risk zone.

**Study notes**
- Focus review on transitions around `LZW_CLEAR`, `free_ent/free_bits` thresholds, and `num_bits` increments.
- Verify invariants after `prefix` realloc: `suffix` relocation and copy correctness.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/lzw/ftzopen.h`

**Purpose**
Declares LZW decoder constants, phase enum, state struct, and internal function prototypes; documents memory-layout and dictionary invariants.

**Important symbols / configuration**
- Buffer/limits: `FT_LZW_IN_BUFF_SIZE`, `FT_LZW_DEFAULT_STACK_SIZE`, `LZW_MAX_BITS`.
- Control codes/flags: `LZW_CLEAR`, `LZW_FIRST`, `LZW_BIT_MASK`, `LZW_BLOCK_MASK`.
- `FT_LzwStateRec`: complete decode state (bit buffer, dictionary tables, stack, source stream, allocator).
- API: `ft_lzwstate_init`, `ft_lzwstate_done`, `ft_lzwstate_reset`, `ft_lzwstate_io`.

**Dependencies**
- Public FreeType base types via `<freetype/freetype.h>`.

**Integration role**
- Shared contract between wrapper (`ftlzw.c`) and decoder implementation (`ftzopen.c`).
- Encodes the reimplementation strategy that avoids large upfront allocations.

**Risks / edge cases**
- Struct fields are tightly coupled to algorithm invariants; accidental external mutation would break decode correctness.
- `buf_tab[16]` is small and depends on precise refill math/bit accounting.

**Study notes**
- The long in-file commentary is key: it explains `prefix/suffix` packing and `free_ent` indexing assumptions; treat as design spec.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/lzw/rules.mk`

**Purpose**
Defines build rules for the FreeType LZW component in single- and multi-object modes.

**Important symbols / configuration**
- `LZW_DIR`, `LZW_COMPILE`: path and compiler command composition.
- `LZW_DRV_SRC := .../ftlzw.c`: only direct C source; decompressor C is included via header dependency chain.
- `LZW_DRV_H`: includes both `ftzopen.h` and `ftzopen.c` as dependencies.
- Object targets: `LZW_DRV_OBJ_S`, `LZW_DRV_OBJ_M`; appended to `DRV_OBJS_S` and `DRV_OBJS_M`.

**Dependencies**
- Global build vars/macros: `SRC_DIR`, `OBJ_DIR`, `FREETYPE_H`, `FT_CFLAGS`, `ANSIFLAGS`, `INCLUDE_FLAGS`.

**Integration role**
- Hooks LZW support into overall FreeType build graph so module is always part of driver object lists when enabled.

**Risks / edge cases**
- Unusual dependency on a `.c` file in header list (`LZW_DRV_H`) reflects direct inclusion model; tooling expecting standard TU boundaries may be confused.
- Any change in `ftzopen.c` forces recompilation of `ftlzw.c` (intentional but coarse-grained).

**Study notes**
- Build model is intentionally single-translation-unit for this feature; keep that in mind before refactoring into separate objects.

