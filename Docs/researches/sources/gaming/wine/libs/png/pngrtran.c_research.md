# Research: sources/gaming/wine/libs/png/pngrtran.c

Source group: `group-020184-991e1c5b4080`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/png/pngrtran.c`

### Purpose
Core libpng **read-side transformation engine**. It:
- Accepts transform requests via public APIs (`png_set_*`).
- Validates call timing/state (`png_rtran_ok`).
- Resolves interactions among transforms in `png_init_read_transformations`.
- Applies per-row pixel mutations in strict order in `png_do_read_transformations`.
- Updates metadata (`png_read_transform_info`) so callers see post-transform image layout.

### Important symbols / configuration
- Compile-time gates: `PNG_READ_*_SUPPORTED` macros heavily partition features (gamma, expand, quantize, rgb<->gray, filler, swap, user transform, etc.).
- Architecture paths:
  - `PNG_ARM_NEON_IMPLEMENTATION` enables NEON fast paths (`png_do_expand_palette_*_neon`, `png_riffle_palette_neon`).
  - `PNG_RISCV_RVV_IMPLEMENTATION` flag exists, but this file mainly shows macro plumbing.
- State/flags:
  - `png_ptr->transformations` bitmask drives pipeline.
  - `png_ptr->flags` carries behavior toggles (CRC behavior, optimize alpha, row-init checks).
  - `png_ptr->mode` includes header/read state and `PNG_BACKGROUND_IS_GRAY`.
- Key setup APIs:
  - CRC behavior: `png_set_crc_action`.
  - Alpha/background/gamma: `png_set_background[_fixed]`, `png_set_alpha_mode[_fixed]`, `png_set_gamma[_fixed]`.
  - Bit depth/color changes: `png_set_scale_16`, `png_set_strip_16`, `png_set_expand*`, `png_set_gray_to_rgb`, `png_set_rgb_to_gray*`.
  - Palette reduction: `png_set_quantize`.
- Pipeline anchor:
  - `png_do_read_transformations` defines canonical transform order (expand -> alpha strip/compose/gamma/etc. -> packing/swaps -> user transform last).

### Dependencies
- Internal header: `pngpriv.h` (types, macros, helper funcs, memory/error APIs).
- Relies on many internal helpers/macros defined elsewhere:
  - gamma math/table builders, composition macros, strip/swap/pack helpers, palette checks.
- Mutates both `png_struct` runtime state and `png_info` metadata (`png_read_transform_info`).

### Integration role
- Called from read flow before/while row decoding (notably via `png_read_start_row` path).
- Acts as bridge between:
  - **User API intent** (`png_set_*`) and
  - **Actual row buffer mutation** plus
  - **Reported output format** (`info_ptr` channels/bit depth/rowbytes).

### Risks / sharp edges
- **Order-sensitive behavior**: many transforms cancel/override others; subtle regressions likely if order changes.
- **Feature-matrix complexity** from `#ifdef`s can hide untested combinations.
- **Palette special-casing** mutates palette in-place in some paths; historical comments note API consistency caveats.
- **Gamma/background/alpha interaction** is intricate; file contains explicit warnings and TODOs (e.g., double-correction caveat with gamma+background+rgb_to_gray).
- **Memory safety reliance** on correct rowbytes/channel updates after each transform.
- **Caller-timing constraints**: setting transforms after row init triggers app errors.

### Study notes
- Read in this order:
  1. `png_set_*` APIs (what flags/state they set).
  2. `png_init_read_transformations` (conflict resolution + precomputation).
  3. `png_do_read_transformations` (execution order truth source).
  4. `png_read_transform_info` (observable output contract).
- For debugging output mismatches, compare:
  - requested flags,
  - post-init flags (`png_init_read_transformations`),
  - final `row_info`/`info_ptr` fields after transforms.
- For performance review, focus on palette expand, gamma-table use, and SIMD-enabled branches.

