# Research: sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/source/ml_encoder_internal.hpp

Source group: `group-021030-d9262dde956f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/source/ml_bit_buffer.hpp`
- Purpose: bit-level read/write utility over `raw_buffer_t<uint8_t>`, with support for stream writes, reads, alignment, and bounded substreams.
- Important symbols/configuration: `bitbuf_t`; constructors for read/write/substream; `put/get/flush/align/reposition/sync`; `_substream_start/_substream_end`; `_enabled` gate for dry-run (`MLW_ENCODE_NO_BITSTREAM` flow).
- Dependencies: tightly coupled to `raw_buffer_t` storage semantics (`reserve`, `set_used`, `begin`, `capacity`), assumes 32-bit word access and little-endian write layout.
- Integration role: foundational I/O primitive used by both encoder (`mlw_encode*`) and decoder (`mlw_decode`) for all bitfield syntax emission/parsing.
- Risks: heavy `assert`-based safety (weak in release); `put` pre-mask assert uses `(1 << len)` which is problematic at `len==32`; `prime()` requires `bitpos/8 < _limit` so repositioning exactly to end can assert; external buffer resize invalidates `_buf`.
- Study notes: substream `flush` blends partial word with parent stream using masks; `extend(exact_resize)` updates `_buf` after reallocation, so writer correctness depends on never keeping stale pointers outside this class.

## FILE: `sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/source/ml_encoder_internal.hpp`
- Purpose: shared internal encoder definitions, compile-time switches, and function declarations for Ethos-U encode paths.
- Important symbols/configuration: `ML_ENCODER_DLL_EXPORT` platform export macro; debug toggles `ENABLE_DEBUG_PACKET` / `ENABLE_DEBUG_BITSTREAM`; protocol constants (`ETHOSU_SLICELEN_BITS`, `ZDIV_*`, `WDIV_UNCOMPRESSED`); core structs `palette_t`, `slice_params_t`, `mle_context_t`.
- Dependencies: public API types from `../include/mlw_encode.h`, bitstream primitive from `ml_bit_buffer.hpp`, STL `vector`.
- Integration role: common contract between `mlw_encode.cpp`, `mlw_encode_fwd.cpp`, `ml_ethosu_encode.cpp`, and decoder (which reuses syntax constants/palette struct).
- Risks: many behavior flags in `mle_context_t` can create subtle mode interactions; export macro path errors if unsupported compiler/platform macros are missing.
- Study notes: `mle_context_t` contains both compression state and allocator callback (`realloc_func`), so lifecycle and memory policy are centralized here.

## FILE: `sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/source/ml_ethosu_encode.cpp`
- Purpose: streaming Ethos-U encoder entrypoint `ml_encode_ethosu_stream` that pulls weight chunks from callback source and emits one continuous encoded stream.
- Important symbols/configuration: `BUFFERING_REQUEST_SIZE`, `INITIAL_OUTPUT_BUFFER`, `VALID_FLAGS = MLW_ENCODE_NO_BITSTREAM`; chunk loop using `ml_weight_source_fn`; context ownership via optional `ctx_out`.
- Dependencies: public encode API (`mlw_encode.h`), internals (`ml_encode_internal`, `ml_encode_eos`, `mle_create_context`), `raw_buffer_t`, `bitbuf_t`.
- Integration role: bridges callback-based producer input with section-by-section encode core, then finalizes EOS and output packaging.
- Risks: assumes source callback respects contract (e.g., non-negative `received`); mostly returns `-1` on failures without granular diagnostics; palette reset behavior depends on per-chunk flags (`MLW_ENCODE_NEW_PALETTE` forced each pass).
- Study notes: when `ctx_out` is null, context is destroyed internally; when non-null, caller must later destroy context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/source/ml_raw_buffer.hpp`
- Purpose: lightweight resizable raw buffer template for trivially copyable types with custom realloc hook.
- Important symbols/configuration: `raw_buffer_t<TYPE>`; `CAPACITY_ALIGN=16`; `reserve/use/set_used/detach/align/remove_left`; `realloc_t` callback signature `void*(*)(void*, size_t, int)`.
- Dependencies: C allocation (`realloc`), `<type_traits>` static check, basic STL helpers.
- Integration role: underlying storage for encoded bytes and temporary weight/zrun vectors across encoder/decoder/bit buffer.
- Risks: `set_used` only allows non-decreasing values; `remove_left(count)` can set `_used` negative if `count > _used`; no explicit bounds check in `use(count)`; ownership semantics after `detach()` rely on caller discipline.
- Study notes: constructor can wrap external memory (`TYPE *data, used, capacity`) but destructor still frees via `_realloc`, so wrapped pointer must be allocator-compatible.

## FILE: `sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/source/mlw_decode.cpp`
- Purpose: Ethos-U bitstream decoder reconstructing signed int16 weights from compressed slices.
- Important symbols/configuration: `ml_decode_internal` slice/chunk decode engine; handles `ZDIV_EOS`, palette updates, GRC unary+remainder parsing; exported C APIs `ml_decode_ethosu_stream` and `mld_free`.
- Dependencies: `mlw_decode.h`, shared syntax/context structs from `ml_encoder_internal.hpp`, bit reader `bitbuf_t`, `raw_buffer_t`.
- Integration role: consumer-side inverse of `mlw_encode.cpp` syntax; validates encoder output path for round-trip behavior.
- Risks: malformed data handling is mostly `assert`-driven (not robust error-return parser); macro `#if NDEBUG || 1` forces non-debug `bitbuf_get` path always; potential large allocations from attacker-controlled counts if untrusted streams are decoded.
- Study notes: zero-run interleaving differs for first slice vs subsequent slices (`new_palette` offset handling), matching encoder’s slice protocol.

## FILE: `sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/source/mlw_encode.cpp`
- Purpose: main Ethos-U compression implementation (palette creation, zero-run decision, GRC parameter search, slice emission, EOS handling, public C encode/context APIs).
- Important symbols/configuration: heuristics `ZERO_FREQ_THRESHOLD`, `MIN_ZERO_RUN_LENGTH`; `create_palette/create_inverse_palette/update_palette`; GRC config tables `w_grc_params`/`z_grc_params`; `search_grc_params`; slice emitters `encode_slice_header`/`encode_slice`; APIs `mle_create_context`, `mle_encode`, `mle_free`.
- Dependencies: public header `mlw_encode.h`, internal structs/macros, `bitbuf_t`, `raw_buffer_t`, STL containers/algorithms.
- Integration role: core implementation behind both one-shot encode (`mle_encode`) and streaming wrapper (`ml_encode_ethosu_stream` via `ml_encode_internal`).
- Risks: many magic constants and format constraints are encoded implicitly; correctness relies on paired encoder/decoder assumptions; release mode drops many invariants due to `assert`; heuristic palette/zrun decisions may be data-sensitive and non-optimal.
- Study notes: supports two syntaxes (`MLW_ENCODE_SYNTAX_ETHOSU`, `_FWD`); context tracks telemetry (`zero_count`, `weights_used`, `distinct_weights`) useful for analysis tooling.

## FILE: `sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/source/mlw_encode_fwd.cpp`
- Purpose: alternative “forward” encoding format with fixed 256-bit header and three payload modes (LUT2, LUT4, RAW).
- Important symbols/configuration: `fwd_header_t` (`raw_mode_flag`, `small_lut_flag`, `zero_adjust`, `lut[16]`, inverse index table); `fold()` signed-to-nonnegative mapping; `fwd_analyse`, `fwd_emit_header`, `ml_encode_fwd`.
- Dependencies: shared encoder context/header, `bitbuf_t`, STL utilities.
- Integration role: invoked when context syntax is `MLW_ENCODE_SYNTAX_ETHOSU_FWD` from `mle_encode`; bypasses regular palette/GRC slice pipeline.
- Risks: strict value-range requirement (effective weights must fit representable adjusted 8-bit RAW or LUT-mapped set); mode forcing with `MLW_ENCODE_NO_PALETTE_LUT` can reduce compression efficiency; return value is byte position (`bits.pos()/8`), so callers assume stream starts at zero.
- Study notes: implementation reserves header first, may emit speculative LUT2 bits during analysis, then rewrites definitive header via substream sync and repositions payload cursor accordingly.

