# Research: sources/base-system/sudo/lib/zlib/zconf.h.in

Source group: `group-008304-22968b8333bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/lib/zlib/inflate.c`
- **Purpose**: Core DEFLATE decompressor implementation (`inflate()`), including zlib/gzip wrapper parsing, dictionary handling, stream reset/copy/sync helpers, and state lifecycle.
- **Important symbols/configuration**:
  - Public API impls: `inflateInit2_`, `inflate`, `inflateReset*`, `inflateEnd`, `inflateSetDictionary`, `inflateSync`, `inflateCopy`, `inflateValidate`, `inflateCodesUsed`.
  - Internal helpers/macros: `inflateStateCheck()`, `updatewindow()`, `syncsearch()`, bit macros (`NEEDBITS`, `BITS`, `DROPBITS`, etc.), `LOAD/RESTORE`.
  - Compile-time switches: `GUNZIP`, `INFLATE_STRICT`, `INFLATE_ALLOW_INVALID_DISTANCE_TOOFAR_ARRR`, `PKZIP_BUG_WORKAROUND`.
- **Dependencies**: `zutil.h` (alloc/mem/checksum helpers), `inftrees.h` (`code`, table builder), `inflate.h` (state struct/modes), `inffast.h` (fast path).
- **Integration role**: Runtime decode engine used by stream APIs and utility wrappers (e.g., `uncompress2_z`); consumes Huffman tables from `inftrees.c`; exports many symbols listed in `zlib.exp` and declared in `zlib.h`.
- **Risks**:
  - High-complexity state machine; subtle bugs can cause decode errors or desync.
  - Correctness depends on macro control flow (`goto inf_leave`) and strict bit-buffer invariants.
  - Behavior differences across compile flags (strictness, gzip support, invalid-distance handling) can impact interoperability/security posture.
- **Study notes**:
  - Map mode transitions in `inflate()` against `inflate.h` enum.
  - Track `hold/bits`, `state->back`, and window (`wsize/whave/wnext`) invariants.
  - Compare slow path (`LEN/DIST/MATCH`) vs `inflate_fast()` entry conditions (`have >= 6 && left >= 258`).

## `sources/base-system/sudo/lib/zlib/inflate.h`
- **Purpose**: Internal inflate state definition and mode enum; not public API.
- **Important symbols/configuration**:
  - `inflate_mode` enum defines full decode state machine.
  - `struct inflate_state` holds stream link, wrapper/check state, window, bit accumulator, dynamic Huffman workspace (`lens/work/codes`), and diagnostics (`back/was/sane`).
  - `NO_GZIP` toggles `GUNZIP`.
- **Dependencies**: Uses `code`/`ENOUGH` from `inftrees.h`; referenced heavily by `inflate.c` and `inftrees.c`.
- **Integration role**: Contract between parser (`inflate.c`) and table generation/fixed-table setup (`inftrees.c`).
- **Risks**:
  - Layout/field semantics are tightly coupled to decode logic; accidental field changes are high risk.
  - `codes[ENOUGH]` sizing depends on constants in `inftrees.h`.
- **Study notes**:
  - Keep the documented transition graph handy when reading `inflate()`.
  - Treat this as private ABI; external code should not include it.

## `sources/base-system/sudo/lib/zlib/inftrees.c`
- **Purpose**: Builds canonical Huffman decode tables for inflate (dynamic and fixed blocks).
- **Important symbols/configuration**:
  - `inflate_table()` builds multi-level decode tables for `CODES/LENS/DISTS`.
  - `inflate_fixed()` installs fixed-block tables.
  - Build flags: `BUILDFIXED`, `MAKEFIXED`, `Z_ONCE`.
  - Constants/tables: `lbase/lext`, `dbase/dext`, `MAXBITS`.
- **Dependencies**: `zutil.h` (runtime helpers), `inftrees.h` (types/constants), `inflate.h` (state), optionally `inffixed.h`.
- **Integration role**: Called from `inflate.c` when parsing dynamic block headers; provides fixed tables for fixed-block decode.
- **Risks**:
  - Table space bounds (`ENOUGH_LENS`, `ENOUGH_DISTS`) are critical; mismatch with root bits can overflow.
  - Thread-safety caveat if `BUILDFIXED` without atomics.
- **Study notes**:
  - Follow `count[] -> offs[] -> work[]` canonical-code flow.
  - Understand op/bits/val encoding in `code` entries (literal, table link, extra bits, EOB, invalid).

## `sources/base-system/sudo/lib/zlib/inftrees.h`
- **Purpose**: Shared definitions for inflate decode table representation and builder APIs.
- **Important symbols/configuration**:
  - `typedef struct code { op, bits, val; }`.
  - Table capacity constants: `ENOUGH_LENS`, `ENOUGH_DISTS`, `ENOUGH`.
  - `codetype` enum and prototypes `inflate_table()`, `inflate_fixed()`.
- **Dependencies**: Consumed by `inflate.c`, `inflate.h`, `inftrees.c`.
- **Integration role**: Defines low-level decode table ABI used across inflate components.
- **Risks**:
  - Changing root bits in callers requires recomputing `ENOUGH_*` (explicitly documented).
- **Study notes**:
  - Read op-bit semantics comment carefully; it explains most decode-branch behavior in `inflate.c`.

## `sources/base-system/sudo/lib/zlib/trees.c`
- **Purpose**: Deflate-side Huffman tree construction, bit emission, and block format selection (stored/static/dynamic).
- **Important symbols/configuration**:
  - Core routines: `_tr_init`, `_tr_flush_block`, `_tr_tally`, `_tr_stored_block`, `_tr_align`, `_tr_flush_bits`.
  - Internals: `build_tree`, `gen_bitlen`, `gen_codes`, `send_tree`, `send_all_trees`, `compress_block`, `detect_data_type`.
  - Compile switches: `GEN_TREES_H`, `ZLIB_DEBUG`, `FORCE_STATIC`, `FORCE_STORED`, `LIT_MEM`.
- **Dependencies**: `deflate.h` (state/types/macros), generated/static tables from `trees.h` unless regenerated.
- **Integration role**: Compression counterpart to inflate table logic; produces DEFLATE blocks that `inflate.c` consumes.
- **Risks**:
  - Bit-level packing logic (`send_bits`, `bi_flush`, `bi_windup`) is easy to break.
  - Huffman overflow rebalance logic in `gen_bitlen()` is correctness-critical.
- **Study notes**:
  - Trace decision path in `_tr_flush_block` for format selection.
  - Compare generated dynamic-tree representation with inflater’s `TABLE/LENLENS/CODELENS` parsing.

## `sources/base-system/sudo/lib/zlib/trees.h`
- **Purpose**: Generated static data tables for deflate (`static_ltree`, `static_dtree`, `_dist_code`, `_length_code`, `base_length`, `base_dist`).
- **Important symbols/configuration**:
  - Used when not generating tables at runtime.
  - Produced by `GEN_TREES_H` flow in `trees.c`.
- **Dependencies**: Included by `trees.c` in non-generation builds.
- **Integration role**: Provides fast, deterministic static Huffman/distance mappings for compressor.
- **Risks**:
  - Hand edits are unsafe; should be regenerated from source generator path.
- **Study notes**:
  - Treat as build artifact source-checked into tree; focus reasoning in `trees.c` algorithms.

## `sources/base-system/sudo/lib/zlib/uncompr.c`
- **Purpose**: Convenience buffer-to-buffer decompression wrappers (`uncompress*` family).
- **Important symbols/configuration**:
  - Main worker: `uncompress2_z()`.
  - Compatibility wrappers: `uncompress2`, `uncompress_z`, `uncompress`.
  - Handles `uInt` chunking for large `z_size_t` inputs/outputs (`max = (uInt)-1`).
- **Dependencies**: Public inflate API from `zlib.h` (`inflateInit`, `inflate`, `inflateEnd`).
- **Integration role**: Simplified one-call API layered on streaming inflate engine.
- **Risks**:
  - Caller must pre-size destination; insufficient space returns `Z_BUF_ERROR`.
  - Error mapping turns some `Z_BUF_ERROR` cases into `Z_DATA_ERROR` when input exhausted.
- **Study notes**:
  - Good entry point for understanding minimum required inflate stream setup/loop patterns.

## `sources/base-system/sudo/lib/zlib/zconf.h.in`
- **Purpose**: Configuration template for platform/compiler feature detection, symbol visibility, type aliases, and optional symbol prefixing.
- **Important symbols/configuration**:
  - Feature toggles from configure (`HAVE_*`, `_FILE_OFFSET_BITS`, etc.).
  - ABI/export macros: `ZEXTERN`, `ZEXPORT`, `ZEXPORTVA`, `ZFALLTHROUGH`.
  - Namespace remapping via `Z_PREFIX` (massive `#define` list).
  - Type system (`z_size_t`, `z_off_t`, `z_off64_t`, `Bytef` etc.) and large-file handling macros.
- **Dependencies**: Included by `zlib.h`; influences all C units.
- **Integration role**: Central portability/ABI contract for the entire zlib build embedded in sudo.
- **Risks**:
  - Misconfigured macros can break ABI, symbol visibility, or large-file behavior.
  - Prefix/export changes affect linkage and compatibility with external consumers.
- **Study notes**:
  - Verify generated `zconf.h` in build outputs for target platform-specific behavior.
  - Cross-check `Z_PREFIX` and export list expectations (`zlib.exp`).

## `sources/base-system/sudo/lib/zlib/zlib.exp`
- **Purpose**: Export symbol list for shared library builds.
- **Important symbols/configuration**:
  - Enumerates public API and selected advanced/undocumented entries (`inflateUndermine`, `inflateValidate`, `inflateCodesUsed`, etc.).
- **Dependencies**: Must match implemented symbols and header declarations.
- **Integration role**: Controls externally visible ABI surface when linking shared zlib in this tree.
- **Risks**:
  - Drift vs `zlib.h` or object files can cause missing-symbol or accidental-export issues.
- **Study notes**:
  - Diff this file against header/API changes during upgrades to catch ABI mismatches early.

## `sources/base-system/sudo/lib/zlib/zlib.h`
- **Purpose**: Public API header for zlib 1.3.2, including stream model, constants, function declarations, and extensive behavioral docs.
- **Important symbols/configuration**:
  - Core types: `z_stream`, `gz_header`, alloc/free callbacks.
  - API sets: deflate/inflate streams, utility `compress/uncompress`, gzip file APIs, checksum APIs, advanced controls.
  - Version macros: `ZLIB_VERSION`, `ZLIB_VERNUM`, etc.
  - Init macros (`deflateInit`, `inflateInit`, etc.) wrapping version/size checks.
- **Dependencies**: Includes `zconf.h`; implemented across multiple C files.
- **Integration role**: Main contract for applications and for internal utility wrappers (`uncompr.c`).
- **Risks**:
  - API/ABI compatibility is tightly tied to this header; mismatch with linked library causes `Z_VERSION_ERROR` and/or runtime issues.
- **Study notes**:
  - Use comments here as authoritative semantics for flush modes, return codes, and dictionary behavior.

## `sources/base-system/sudo/lib/zlib/zutil.c`
- **Purpose**: Common utility/runtime support: version/compile flags, error string mapping, memory and fallback byte operations, platform alloc glue.
- **Important symbols/configuration**:
  - `z_errmsg[]`, `zError()`, `zlibVersion()`, `zlibCompileFlags()`.
  - Allocators: `zcalloc`, `zcfree` (platform-specific branches).
  - Optional fallback mem routines when `HAVE_MEMCPY` is absent: `zmemcpy`, `zmemcmp`, `zmemzero`.
  - Conditional debug helper `z_error`.
- **Dependencies**: `zutil.h`; optional `gzguts.h` when not `Z_SOLO`.
- **Integration role**: Shared support layer used by deflate/inflate/gz paths.
- **Risks**:
  - Platform-specific allocator branches (notably 16-bit) are fragile legacy paths.
  - Compile-flag reporting must stay aligned with documented bit layout in `zlib.h`.
- **Study notes**:
  - `zlibCompileFlags()` is useful for runtime diagnostics of build options affecting behavior.

