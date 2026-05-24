# Research: sources/graphics/mesa/src/freedreno/rnn/meson.build

Source group: `group-020946-07807f86cc05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/rnn/colors.c`
- **Purpose:** Defines two global color palettes for decoder/rendered output.
- **Important symbols:** `envy_null_colors` (all empty strings, disables color), `envy_def_colors` (ANSI escape sequences by semantic token).
- **Dependencies:** `colors.h` only.
- **Integration role:** `rnndeccontext.colors` points at one of these palettes; decoding/printing code wraps tokens with these fields.
- **Risks:** ANSI escapes assume terminal support; non-terminal consumers may need `envy_null_colors`.
- **Study notes:** Color categories map directly to parser/decoder concepts (`rname`, `eval`, `err`, etc.), so styling changes are centralized here.

## FILE: `sources/graphics/mesa/src/freedreno/rnn/colors.h`
- **Purpose:** Declares the color-token schema used by decoder output.
- **Important symbols:** `struct envy_colors` fields (`iname`, `rname`, `num`, `err`, ...), externs `envy_null_colors`, `envy_def_colors`.
- **Dependencies:** None beyond standard C declarations.
- **Integration role:** Shared contract between rendering logic (`rnndec.c`) and concrete palettes (`colors.c`).
- **Risks:** Any new output token type requires struct/API changes across call sites.
- **Study notes:** Field comments are semantic, not UI-specific, which keeps decoder output extensible.

## FILE: `sources/graphics/mesa/src/freedreno/rnn/meson.build`
- **Purpose:** Builds `freedreno_rnn` as a static library from parser/decoder/path/color sources.
- **Important symbols/config:** `libfreedreno_rnn_files`; `static_library('freedreno_rnn', ...)`; `-DRNN_DEF_PATH="..."`; `gnu_symbol_visibility: 'hidden'`; `build_by_default: false`.
- **Dependencies:** `dep_libxml2`, `idep_mesautil`, include dirs `inc_src`, `inc_include`.
- **Integration role:** Injects default DB search path (`RNN_DEF_PATH`) used at runtime in `rnn.c`.
- **Risks:** Library not built by default, so downstream build wiring must explicitly request it.
- **Study notes:** Compile-time default path + runtime `RNN_PATH` env var is the key config model.

## FILE: `sources/graphics/mesa/src/freedreno/rnn/path.c`
- **Purpose:** Locates and opens database/schema files from a colon-separated search path.
- **Important symbols:** `find_in_path(name, path, pfullname)`; extension probing `""` then `".gz"`.
- **Dependencies:** `util.h` (`ARRAY_SIZE`), libc (`strchr`, `strlen`, `asprintf`, `fopen`).
- **Integration role:** Used by `rnn.c` to resolve XML DB files and schema files.
- **Risks:** `asprintf` failure returns early; empty path segments are skipped; caller must manage returned `pfullname`.
- **Study notes:** Function returns an open `FILE*` only for existence/openability checks; some callers reopen by path later.

## FILE: `sources/graphics/mesa/src/freedreno/rnn/rnn.c`
- **Purpose:** Core XML ingestion and normalization pipeline for the register database (`rnndb`).
- **Important symbols:** `rnn_init`, `rnn_newdb`, `rnn_parsefile`, `rnn_prepdb`, `rnn_findenum/findbitset/finddomain/findspectype`; large internal `parse*`/`prep*` helpers.
- **Dependencies:** libxml2 parser + schema validation APIs, Mesa `os_get_option` (via `util/u_debug.h`), local `util.h` macros, `find_in_path`.
- **Configuration:** Runtime `RNN_PATH`; fallback compile-time `RNN_DEF_PATH`; XML `schemaLocation` drives schema resolution.
- **Integration role:** Produces resolved typed structures (enums/bitsets/domains/variants/group expansion) consumed by `rnndec`.
- **Risks:** Hard-fail paths exist (`exit(-1)`, `abort()`); heavy heap allocation with no teardown in this unit; several parse errors are non-fatal (`estatus`) so partially-populated DB states are possible.
- **Study notes:** Two-phase model is critical: parse raw XML first, then `rnn_prepdb` resolves references, variants, prefixes, inferred types, and inline expansions.

## FILE: `sources/graphics/mesa/src/freedreno/rnn/rnn.h`
- **Purpose:** Public data model and API for parsed/prepared RNN DB.
- **Important symbols:** Struct graph (`rnndb`, `rnnenum`, `rnnbitset`, `rnndomain`, `rnndelem`, `rnntypeinfo`, variant structs); enums `rnnttype`, `rnnetype`, `rnnaccess`; `typeinfo_mask()` helper.
- **Dependencies:** stdint/stdlib.
- **Integration role:** Shared ABI between parser (`rnn.c`) and decoder (`rnndec.c`) and any external consumers.
- **Risks:** Memory ownership/lifetime is implicit; many pointers refer to shared strings/objects, so ad-hoc mutation/free is dangerous.
- **Study notes:** `typeinfo_mask()` underpins decoding bit extraction; `high==63` special-case avoids undefined shift behavior.

## FILE: `sources/graphics/mesa/src/freedreno/rnn/rnndec.c`
- **Purpose:** Decodes numeric register values and addresses into symbolic, variant-aware strings.
- **Important symbols:** `rnndec_newcontext`, `rnndec_varadd`, `rnndec_varmatch`, `rnndec_decodeval`, `rnndec_decodeaddr`, `rnndec_decodereg`; recursive `trymatch` and `tryreg`.
- **Dependencies:** `rnn.h`, `colors.h`, `util.h`, libc; compiler macro `FALLTHROUGH`.
- **Integration role:** Runtime interpretation layer on top of prepared DB (`rnn_prepdb` output), including enums/bitsets/fixed/float/address hierarchy decoding.
- **Risks:** String assembly is `asprintf`-heavy and caller-owned; `write` parameter is threaded but currently unused for access-policy enforcement; `rnndec_decode_enum_value` returns `int` (possible truncation/sentinel ambiguity for large values).
- **Study notes:** Variant filtering (`rnndec_varmatch`) is central: same logical register tree can decode differently per selected varset.

## FILE: `sources/graphics/mesa/src/freedreno/rnn/rnndec.h`
- **Purpose:** Public decoder context/address-info API.
- **Important symbols:** `rnndeccontext` (db + chosen variants + colors), `rnndecaddrinfo`, decode/query function prototypes.
- **Dependencies:** `rnn.h`, `colors.h`.
- **Integration role:** Defines how tools configure variant selection and consume decoded names/values.
- **Risks:** API relies on external lifetime management for returned heap strings/structs.
- **Study notes:** Color selection is per-context, allowing same decode logic with/without ANSI output.

## FILE: `sources/graphics/mesa/src/freedreno/rnn/util.h`
- **Purpose:** Shared low-level helpers/macros (dynamic arrays, bit/arith helpers, misc declarations).
- **Important symbols:** `ADDARRAY`, `FINDARRAY`, `ARRAY_SIZE`, `min/max`, `CEILDIV`, `extr/extrs/sext/insrt`, `clog2`, `struct envy_loc`, `find_in_path` declaration.
- **Dependencies:** stdlib/stdio/inttypes.
- **Integration role:** Foundational utility layer used by parser/decoder/path modules.
- **Risks:** `ADDARRAY` does not check `realloc` failure; many macros are GNU-extension style (`typeof`, statement expressions), limiting strict portability.
- **Study notes:** Dynamic-array convention (`field`, `fieldnum`, `fieldmax`) is pervasive across all core structs, so understanding `ADDARRAY` is essential.

