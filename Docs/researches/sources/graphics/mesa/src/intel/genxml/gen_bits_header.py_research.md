# Research: sources/graphics/mesa/src/intel/genxml/gen_bits_header.py

Source group: `group-021534-56c50b29f020`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/genxml/gen80.xml`
- **Purpose:** Broadwell (Gen8, `gen="8"`) hardware command/schema spec for Intel GPU packets, state structs, enums, and MMIO registers.
- **Important symbols/configuration:** Imports `gen75.xml` then excludes/redefines selected items; defines many core render/video/MI commands (`3DSTATE_*`, `PIPE_CONTROL`, `STATE_BASE_ADDRESS`, `MI_*`, `MFX_*`), state structs (`RENDER_SURFACE_STATE`, `SAMPLER_STATE`, etc.), and registers (`FAULT_REG`, `*_INSTDONE`, ring ctl).
- **Dependencies:** Consumed by `intel_genxml` tooling and generators (`gen_pack_header.py`, `gen_bits_header.py`); relies on XML import/merge semantics.
- **Integration role:** Source-of-truth for generated C/OpenCL pack headers used by Mesa Intel drivers to emit exact command buffers and parse field geometry.
- **Risks:** Bitfield mistakes are high-impact (GPU hangs, faults, silent corruption); `mbz/mbo/nonzero` contract violations; import override drift from parent gen; engine tagging mistakes can hide/over-include instructions.
- **Study notes:** Read by subsystem: render pipeline state (`3DSTATE_*`), media codec (`MFX_*`/`MFD_*`), low-level sync/memory ops (`MI_*`/`PIPE_CONTROL`), then cross-check generated `gen80_*_pack.h`.

### `sources/graphics/mesa/src/intel/genxml/genX_cl_helpers.h`
- **Purpose:** OpenCL-side bit/field packing helpers used by generated `*_cl_pack.h` headers.
- **Important symbols/configuration:** `util_bitpack_*` families for uint/sint/fixed/float; `__gen_offset`, `__gen_address`; `ALWAYS_INLINE`; `UNUSED`.
- **Dependencies:** `compiler/libcl/libcl.h` (`BITFIELD64_MASK`, `CLAMP`, rounding helpers, numeric limits).
- **Integration role:** Replaces host-side packing helpers when compiling OpenCL kernels that build command/state payloads.
- **Risks:** Minimal runtime validation (no assert-heavy checks); correctness depends on libcl math/macros and bit-width assumptions.
- **Study notes:** Compare behavior with `genX_helpers.h`/`util/bitpack_helpers.h` to spot host-vs-OpenCL semantic differences (especially address truncation and clamping).

### `sources/graphics/mesa/src/intel/genxml/genX_cl_pack.h`
- **Purpose:** Version-dispatch include shim for generated OpenCL pack headers.
- **Important symbols/configuration:** Requires `GFX_VERx10`; maps values (`40..350`) to `genxml/*_cl_pack.h`; hard error on unknown gens.
- **Dependencies:** Build-time `GFX_VERx10` define; generated per-gen CL headers.
- **Integration role:** Single stable include point for CL pack users across hardware generations.
- **Risks:** New platform enablement fails until mapping is updated.
- **Study notes:** Keep this table in sync with generator output and supported `devinfo->verx10` set.

### `sources/graphics/mesa/src/intel/genxml/genX_helpers.h`
- **Purpose:** Host-side helper primitives for generated non-OpenCL pack headers.
- **Important symbols/configuration:** `__gen_offset(_nonzero)`, `__gen_address`; `__gen_validate_value`; requires caller-provided `__gen_address_type`, `__gen_user_data`, and `__gen_combine_address`.
- **Dependencies:** Assert/debug environment and caller integration macros/types.
- **Integration role:** Centralizes address composition and debug-time field validation for all generated host packers.
- **Risks:** Misdefined `__gen_combine_address` or address type breaks all packet emission; debug assertions may hide release-only misuse.
- **Study notes:** Understand `end==31` vs `<63` address handling before modifying packet/address field generation.

### `sources/graphics/mesa/src/intel/genxml/genX_pack.h`
- **Purpose:** Version-dispatch include shim for generated host pack headers.
- **Important symbols/configuration:** `GFX_VERx10` switch to `genxml/*_pack.h`; compile-time error for unsupported gens.
- **Dependencies:** Generated per-gen pack headers and build macro definition.
- **Integration role:** Canonical include used by host driver code that emits packets.
- **Risks:** Missing table entry blocks compilation for new generation.
- **Study notes:** Mirror changes with `genX_cl_pack.h` and `genX_video_pack.h` when adding platforms.

### `sources/graphics/mesa/src/intel/genxml/genX_rt_cl_pack.h`
- **Purpose:** OpenCL RT pack include selector for RT-capable generations only.
- **Important symbols/configuration:** `GFX_VERx10 < 125` intentionally no-op; otherwise maps to `gen125/xe2/xe3/xe3p` RT CL headers.
- **Dependencies:** Generated RT CL headers; `GFX_VERx10`.
- **Integration role:** Guards RT packet availability by platform capability boundary.
- **Risks:** Silent “no RT support” path for older gens can mask accidental usage unless callers also gate features.
- **Study notes:** Validate RT feature checks at call sites match this header’s generation cutoff.

### `sources/graphics/mesa/src/intel/genxml/genX_rt_pack.h`
- **Purpose:** Host-side RT pack include selector for RT-capable gens.
- **Important symbols/configuration:** Same generation gating pattern as RT CL variant.
- **Dependencies:** Generated `*_rt_pack.h` files and `GFX_VERx10`.
- **Integration role:** Unified RT packet include for host driver code.
- **Risks:** Platform matrix drift between RT and non-RT dispatch headers.
- **Study notes:** Audit alongside `genX_rt_cl_pack.h` during RT platform bring-up.

### `sources/graphics/mesa/src/intel/genxml/genX_video_pack.h`
- **Purpose:** Version-dispatch include shim for generated video pack headers.
- **Important symbols/configuration:** Full generation map (`40..350`) to `*_video_pack.h`.
- **Dependencies:** Generated video pack headers; `GFX_VERx10`.
- **Integration role:** Stable include for media/video command packing paths.
- **Risks:** New gen omissions break media builds specifically.
- **Study notes:** Keep synchronized with actual video engine support in XML and build configuration.

### `sources/graphics/mesa/src/intel/genxml/gen_bits_header.py`
- **Purpose:** Generates a C header exposing per-generation bitfield metadata (`length`, `bits`, `start`) for selected symbols.
- **Important symbols/configuration:** `--include-symbols` (required), `--engines` filter (default `render`), `--cpp-guard`; emits per-gen macros plus `devinfo->verx10` switch helpers.
- **Dependencies:** `intel_genxml`, `mako`, local `util.py`, `intel_device_info`.
- **Integration role:** Provides lightweight introspection helpers for code needing field sizes/offsets across gens without parsing XML at runtime.
- **Risks:** Engine filtering or symbol allowlisting can silently omit expected metadata; stale generation switch table requires manual updates.
- **Study notes:** Follow `Container/Field/XmlParser` flow; verify that imports are merged before metadata extraction.

### `sources/graphics/mesa/src/intel/genxml/gen_macros.h`
- **Purpose:** Compile-time generation prefixing utilities and generation constants.
- **Important symbols/configuration:** `GFX_VERx10` required; defines `GFX_VER`, `GENX(X)`, `genX(x)` mapping per generation.
- **Dependencies:** Build system must set `GFX_VERx10`.
- **Integration role:** Enables single-source per-gen code by macro-expanding symbol names to generation-specific identifiers.
- **Risks:** Any new generation requires explicit mapping; otherwise hard compile failure.
- **Study notes:** This file is foundational for all `GENX(...)`-style generated/templated Intel driver code.

### `sources/graphics/mesa/src/intel/genxml/gen_pack_header.py`
- **Purpose:** Main generator that turns one genxml input into C/OpenCL pack headers with structs/enums and pack (and optional repack) functions.
- **Important symbols/configuration:** CLI flags `--engines`, `--include-symbols`, `--opencl`, `--repack`; classes `Field`, `Group`, `Parser`; emits header preamble, type defs, and bitpacking code paths.
- **Dependencies:** `intel_genxml`, `util.py`, Python stdlib (`argparse`, `ast`, `re`, etc.); generated headers depend on `genX_helpers.h` or `genX_cl_helpers.h`.
- **Integration role:** Core codegen pipeline from XML schema to runtime packet emitters used by Mesa Intel driver paths.
- **Risks:** Generator logic bugs affect all produced headers; address-field coalescing and 64-bit split handling are delicate; repack path complexity can diverge from pack semantics.
- **Study notes:** Focus on `Group.collect_dwords*` and `emit_pack_function` to understand actual emitted binary layout decisions.

### `sources/graphics/mesa/src/intel/genxml/gen_sort_tags.py`
- **Purpose:** Canonicalizes/sorts genxml tag order and optionally validates normalization.
- **Important symbols/configuration:** `--validate`, `--bits-format {new,old}`, default file glob `*.xml`.
- **Dependencies:** `intel_genxml` normalization/sort/equivalence APIs.
- **Integration role:** Repository hygiene tool to keep XML deterministic and review-friendly.
- **Risks:** Validation mode can fail CI if contributors edit XML without normalization pass.
- **Study notes:** Use in pre-submit workflows after XML edits, especially when converting bits format.

### `sources/graphics/mesa/src/intel/genxml/genxml_import.py`
- **Purpose:** Manages XML import structure: optimize/import/flatten/validate duplication against imports.
- **Important symbols/configuration:** Mutually exclusive modes `--import`, `--flatten`, `--validate`; sorts files before processing.
- **Dependencies:** `intel_genxml` import graph operations.
- **Integration role:** Maintains DRY inheritance across genxml files and ensures imported content isn’t redundantly duplicated.
- **Risks:** Incorrect flatten/import operations can cause large semantic diffs or accidental spec divergence.
- **Study notes:** Use `--validate` in CI-style checks; use `--import` to repair duplicate local definitions after manual edits.

