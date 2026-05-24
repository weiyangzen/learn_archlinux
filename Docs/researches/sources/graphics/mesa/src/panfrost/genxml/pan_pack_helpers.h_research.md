# Research: sources/graphics/mesa/src/panfrost/genxml/pan_pack_helpers.h

Source group: `group-021732-bfc925462548`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/genxml/gen_pack.py`
- **Purpose**: Python code generator that parses Panfrost XML (`<panxml>`) and emits C headers with structs, enums, pack/unpack macros, print helpers, and aggregate layout helpers.
- **Important symbols/config**:
  - `global_prefix = "mali"` controls emitted naming.
  - `Parser` orchestrates XML callbacks and emit flow (`emit_struct`, `emit_enum`, `emit_aggregate`).
  - `Field`, `Group`, `Aggregate`, `Value` model XML schema.
  - `MODIFIERS` + `parse_modifier`: supports `shr`, `minus`, `align`, `log2` transforms.
  - `no-direct-packing` on structs suppresses generated pack/unpack.
- **Dependencies**:
  - Python stdlib: `argparse`, `xml.parsers.expat`, `functools.reduce`.
  - Generated code depends on `genxml/pan_pack_helpers.h` helpers (`util_bitpack_*`, unpack macros, etc.).
- **Integration role**: Core bridge from architecture XML specs (`v4..v14.xml`) into compile-time C interfaces consumed by panfrost encode/decode paths.
- **Risks**:
  - Heavy reliance on `assert` for correctness (modifier validity, align/power-of-two, sizes); malformed XML fails generation hard.
  - Unknown field type handling emits `#error` paths; schema drift can break builds.
  - Macro-based emitted code is hard to debug and sensitive to naming collisions.
- **Study notes**:
  - Trace lifecycle: `start_element` -> object model build -> `end_element` emit.
  - Focus on `collect_words/collect_fields` for bit-range mapping and multiword fields.

## `sources/graphics/mesa/src/panfrost/genxml/meson.build`
- **Purpose**: Build wiring for generator + per-architecture decode libraries.
- **Important symbols/config**:
  - `pan_packers` custom targets generate `*_pack.h` from `gen_pack.py` + `*.xml`.
  - Architectures enabled: `common`, `v4`, `v5`, `v6`, `v7`, `v9`, `v10`, `v12`, `v13`, `v14`.
  - `libpanfrost_decode_per_arch`: static libs with `-DPAN_ARCH=<ver>`.
  - `idep_pan_packers`: dependency exposing generated headers.
- **Dependencies**: `prog_python`, Mesa includes (`inc_include`, `inc_src`, `inc_panfrost`), `dep_libdrm`, `idep_nir`, `idep_mesautil`, optional gtest.
- **Integration role**: Ensures XML/header generation happens before compilation and ties per-arch decoders into `libpanfrost_decode`.
- **Risks**:
  - New architecture requires edits in multiple loops.
  - Generation failures surface as build-time failures; no fallback artifacts.
- **Study notes**:
  - Check this file first when adding/removing an XML architecture.
  - `capture: true` means generated header content comes from script stdout.

## `sources/graphics/mesa/src/panfrost/genxml/pan_pack_helpers.h`
- **Purpose**: Shared C helper layer used by generated pack/unpack headers.
- **Important symbols/config**:
  - Unpack macros: `__gen_unpack_uint/sint/ulod/slod/float/padded`.
  - Pack helper: `__gen_padded`.
  - User macros: `pan_pack`, `pan_unpack`, `pan_print`, `pan_size`, `pan_alignment`, section helpers, `pan_merge`.
  - OpenCL gating: disables `fprintf`, excludes pointer-cast helpers under `__OPENCL_VERSION__`.
  - Constants: `MALI_TILE_SHIFT`, `MALI_TILE_LENGTH`.
- **Dependencies**: `compiler/libcl/libcl.h`, `util/bitpack_helpers.h`, stdio/inttypes outside OpenCL.
- **Integration role**: Runtime substrate that generated macros call; defines calling conventions and cross-language compatibility boundaries.
- **Risks**:
  - Macro-heavy API may hide type mistakes.
  - OpenCL/non-OpenCL divergence can mask debug output and unsafe pointer assumptions.
- **Study notes**:
  - Understand `pan_pack` for-loop idiom (single-pass scoped initializer + auto pack call).
  - `mali_component_swizzle()` is used by generated print code for swizzle decoding.

## `sources/graphics/mesa/src/panfrost/genxml/v10.xml`
- **Purpose**: Architecture-10 Panfrost hardware schema for descriptors, command stream ops, framebuffer/RT layouts, tiler state, shader/draw state.
- **Important symbols/config**:
  - Large enum families: formats, swizzles, shader stages, opcodes (`CS Opcode`), pipeline modes.
  - Command stream structs (`CS *`) encode 64-bit instruction packets (`size="2"` words).
  - Descriptor families: `Attribute`, `Buffer`, `Texture`, `Sampler`, `Shader Program`, plane variants.
  - Render targets/framebuffer: RGB/YUV/AFBC/AFRC variants; `aggregate name="Framebuffer"` with section offsets.
  - Frequent field modifiers (`minus`, `shr`, `log2`, `align`) indicate encoded-vs-logical value transforms.
- **Dependencies**:
  - Parsed by `gen_pack.py`; generated headers use `pan_pack_helpers.h`.
  - Struct references are recursive/compositional (`type="..."` points to prior structs/enums).
- **Integration role**: Canonical source for v10 pack/unpack ABI used by panfrost command emission and decode tooling.
- **Risks**:
  - Overlapping union-like fields and variant structs depend on correct mode selection by caller.
  - Default values are semantic; wrong defaults alter HW behavior subtly.
  - Modifier misuse can silently misencode if assertions are compiled out in release flows.
- **Study notes**:
  - Start with `Descriptor Type`, `CS Opcode`, `Framebuffer Parameters`, `Draw`.
  - Track which fields are documentation-only comments vs enforced schema constraints.

## `sources/graphics/mesa/src/panfrost/genxml/v12.xml`
- **Purpose**: Architecture-12 schema, broadly compatible with v10 model but with extended command set and widened/retuned state encodings.
- **Important symbols/config**:
  - Expanded CS model: new opcodes/enums (`RUN_IDVS2`, `LOGIC_OP32`, `SET_STATE*`, scoreboard-related enums).
  - More explicit CS control enums (`CS Progress Increment`, `CS Defer Mode`, `CS Wait Mode`, sync error enums).
  - Descriptor/layout changes: additional high bits/stride splits (`Size hi`, `Surface Stride hi`, 48-bit pointer fields in some plane structs).
  - New graphics controls: VRS-related enums/fields (`VRS Draw Rate`, `VRS Image Rate`, combiners), conservative raster controls.
  - Framebuffer aggregate offset differs from v10 (`Padding` at `offset="72"` in shown content).
- **Dependencies**: Same generator/helper pipeline as v10; relies on consistent enum/struct resolution order.
- **Integration role**: Defines v12-specific ABI and behavior, allowing the same generator/build system to emit version-correct headers/libs.
- **Risks**:
  - Near-duplicate names across versions can cause incorrect cross-version assumptions.
  - Bit-width and semantic changes (e.g., opcode fields, stride split fields) are high-risk for backport/copy-paste mistakes.
- **Study notes**:
  - Compare against v10 by subsystem (CS, descriptors, framebuffer, draw) rather than line-by-line.
  - Pay attention to fields whose type changed from `bool` to explicit enum controls.



