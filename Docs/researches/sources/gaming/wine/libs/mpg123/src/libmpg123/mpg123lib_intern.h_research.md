# Research: sources/gaming/wine/libs/mpg123/src/libmpg123/mpg123lib_intern.h

Source group: `group-020173-784d3c6162b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/l12tabs.h`
- **Purpose:** Auto-generated Layer I/II decode lookup tables (`calctables l12` output): quantization multipliers (`layer12_table`) and grouped sample decode maps (`grp_3tab`, `grp_5tab`, `grp_9tab`).
- **Important symbols/config:** `RUNTIME_TABLES`, `REAL_IS_FLOAT`, `REAL_IS_FIXED`, `ALIGNED(16)`, `layer12_table[27][64]`, grouped tables with fixed sizes (96/384/3072).
- **Dependencies/integration:** Consumed by Layer I/II decode paths (notably `layer2.c` grouped decode and `init_layer12_*` setup into `fr->muls`).
- **Risks:** Table corruption/regeneration mismatch breaks decoding silently; compile-time mode mismatch (runtime vs static, float vs fixed) can produce invalid scale values; large static blobs increase binary/data footprint.
- **Study notes:** Treat as generated artifact; verify generator and compile flags before editing behavior elsewhere.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/l2tables.h`
- **Purpose:** Static Layer II bit-allocation tables (`alloc_0..alloc_4`) used to interpret bit allocation per subband/channel.
- **Important symbols/config:** `struct al_table` entries are `{bits, d}` with `d<0` meaning direct dequant offset and `d>=0` implying grouped table usage.
- **Dependencies/integration:** Selected in `II_select_table()` (`layer2.c`) based on sample rate/stereo/bitrate index; drives how many bits are read and how samples are reconstructed.
- **Risks:** Magic constants are spec-sensitive; any struct layout mismatch with `al_table` definition elsewhere is catastrophic; editing table lengths/order can desync pointer stepping (`alloc+=(1<<step)`).
- **Study notes:** Validate against ISO layer II allocation tables before changes.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/l3bandgain.h`
- **Purpose:** Shared Layer III band index/diff tables (`bandInfo[9]`) plus fixed-point gain scale metadata (`gainpow2_scale`) for table generation/decode.
- **Important symbols/config:** `bandInfoStruct` fields (`longIdx/longDiff/shortIdx/shortDiff`); `gainpow2_scale` exists under `REAL_IS_FIXED || CALCTABLES`.
- **Dependencies/integration:** Used by `layer3.c` for region boundaries, short/long band traversal, stereo processing, and gain scaling initialization.
- **Risks:** Off-by-one/out-of-range band access is high-impact; comments indicate historical bug-fix tuning, so “small” edits may regress correctness.
- **Study notes:** Keep close to bitstream spec tables; pair review with `III_i_stereo` and dequant band limit code.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/layer1.c`
- **Purpose:** Layer I frame decode pipeline: bit allocation/scalefactor read, sample dequantization, synthesis callback dispatch.
- **Important symbols/config:** `check_balloc()`, `I_step_one()`, `I_step_two()`, `INT123_do_layer1()`, `NEED_BITS`, `MINUS_SHIFT`, `fr->muls`, `fr->synth_mono/stereo`.
- **Dependencies/integration:** Depends on `getbits.h`, internal frame state (`mpg123_handle`), layer12 multiplier tables pre-initialized in `fr->muls`.
- **Risks:** Bit budget errors propagate quickly; `SINGLE_MIX` is explicitly noted as not really handled; fixed-point shift logic is fragile (`MINUS_SHIFT` workaround).
- **Study notes:** Good entry for understanding Layer I decode flow and shared Layer I/II scaling path.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/layer2.c`
- **Purpose:** Layer II decode implementation plus shared Layer I/II table initialization helpers.
- **Important symbols/config:** `INT123_init_layer12_*`, `II_step_one()`, `II_step_two()`, `II_select_table()`, `INT123_do_layer2()`, compile guards `NO_LAYER2`, `NO_LAYER12`, `RUNTIME_TABLES`, `OPT_MMXORSSE`.
- **Dependencies/integration:** Uses `l2tables.h` allocation tables and `l12tabs.h` quant/group tables; outputs to synth callbacks.
- **Risks:** Complex pointer arithmetic on alloc tables and bit allocation arrays; grouped decode path relies on exact `grp_*` mapping; historic comments suggest stereo/joint-stereo edge-case sensitivity.
- **Study notes:** Verify `jsbound` handling and `scale` indexing when debugging channel artifacts.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/layer3.c`
- **Purpose:** Full Layer III decode engine: side-info parse, scalefactors, Huffman decode/dequant, stereo processing, antialias, IMDCT/hybrid synthesis.
- **Important symbols/config:** `III_get_side_info`, `III_get_scale_factors_1/2`, `III_dequantize_sample`, `III_i_stereo`, `III_antialias`, `III_hybrid`, `INT123_do_layer3`; heavy feature flags (`USE_NEW_HUFFTABLE`, `OPT_*`, `RUNTIME_TABLES`, `REAL_IS_FIXED`).
- **Dependencies/integration:** Pulls from `huffman/newhuffman`, `l3tabs.h`, `l3bandgain.h`, bitreader, CPU-specific DCT backends, and synth callbacks.
- **Risks:** Highest-complexity decoder path; many bit/array boundary conditions; historical CVE-related guards exist (maxband checks), so boundary edits are security-sensitive.
- **Study notes:** Trace in order `side info -> scalefac -> dequant -> stereo tools -> hybrid` for maintainability work.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/lfs_wrap.c`
- **Purpose:** Large-file and I/O wrapper layer bridging legacy `off_t` APIs/callbacks to internal `int64_t` core.
- **Important symbols/config:** `wrap_data`, `wrap_get/destroy`, conversion macros (`OFF_CONV`, `OFF_RETURN`), `INT123_wrap_open`, `wrap_read/wrap_lseek`, `internal_read64/internal_lseek64`; flags `LFS_LARGEFILE_64`, `FORCED_OFF_64`, `SIZEOF_OFF_T`, `TIMEOUT_READ`.
- **Dependencies/integration:** Used by public open/seek/index APIs in `libmpg123.c`; stores wrapper handle via `INT123_wrap_handle`.
- **Risks:** API-surface complexity across `_32/_64/native`; overflow/error-path correctness is critical; cleanup ownership (`my_fd`, handle cleanup callback) must stay consistent.
- **Study notes:** Focus on state transitions of `iotype` and resource lifetime when auditing leaks/FD misuse.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/lfs_wrap.h`
- **Purpose:** Internal interface contract for wrapper-backed open/close plumbing.
- **Important symbols/config:** `INT123_wrap_handle`, `INT123_set_err`, `INT123_wrap_open`, `INT123_wrap_destroy`, `LFS_WRAP_NONE`.
- **Dependencies/integration:** Consumed mainly by `libmpg123.c` and implemented by `lfs_wrap.c`; intentionally isolates I/O wrapping from decoder internals.
- **Risks:** Small API but high coupling to wrapper lifecycle; misuse can orphan wrapper resources or lose proper error propagation.
- **Study notes:** Read together with `lfs_wrap.c` and `mpg123_handle.wrapperdata` ownership points.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/libmpg123.c`
- **Purpose:** Main library control plane: handle lifecycle, parameter APIs, open/read/decode loops, seek/scan/index/meta/error interfaces.
- **Important symbols/config:** `mpg123_parnew/new/delete/close`, `mpg123_decode*`, `get_next_frame`, `decode_the_frame`, `mpg123_seek64/feedseek64/seek_frame64`, `INT123_decode_update`, feature flags (`GAPLESS`, `RUNTIME_TABLES`, `PORTABLE_API`, `NO_*`).
- **Dependencies/integration:** Central orchestrator calling parser/frame/decoder layers and lfs wrapper APIs; exports public ABI behavior.
- **Risks:** Stateful interactions (`to_decode`, `new_format`, `header_change`, reservoirs/buffers) are subtle; multiple compile-time feature matrices increase regression risk.
- **Study notes:** For behavior bugs, start with `get_next_frame()` + `mpg123_decode_frame64()` control flow and `INT123_decode_update()` transitions.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/mpeghead.h`
- **Purpose:** Canonical MPEG header bit masks/extractors and comparison masks.
- **Important symbols/config:** `HDR_*` masks and `HDR_*_VAL(h)` extractors, `HDR_CMPMASK`, `HDR_SAMEMASK`, `HDR_FREE_FORMAT`.
- **Dependencies/integration:** Used by parsing/header validation code (elsewhere) for frame matching, stream continuity checks, free-format handling.
- **Risks:** Bitmask errors would break sync/parse globally; file warns not to hand-edit masks and includes generator snippet.
- **Study notes:** Trust generation recipe; treat as low-level parsing contract.

## `sources/gaming/wine/libs/mpg123/src/libmpg123/mpg123lib_intern.h`
- **Purpose:** Core internal definitions: compile-time feature wiring, numeric `real` model (float/fixed), math/scaling macros, constants, internal prototypes.
- **Important symbols/config:** `REAL_IS_FLOAT/REAL_IS_FIXED`, fixed-point scaling macros (`DOUBLE_TO_REAL*`, `REAL_MUL*`), arch asm fast paths (`OPT_I386/OPT_PPC/OPT_ARM`), decoder constants (`SBLIMIT`, `SSLIMIT`, `SCALE_BLOCK`), verbosity helpers.
- **Dependencies/integration:** Included by most lib sources; determines arithmetic semantics and many code paths at compile time.
- **Risks:** Macro-heavy numeric layer is easy to break and hard to test exhaustively across architectures/build flags; undefined-behavior avoidance relies on careful macro usage.
- **Study notes:** Any DSP/math change should be reviewed against both float and fixed builds, with architecture-optimized paths in scope.

