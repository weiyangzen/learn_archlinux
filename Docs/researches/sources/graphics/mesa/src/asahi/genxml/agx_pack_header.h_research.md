# Research: sources/graphics/mesa/src/asahi/genxml/agx_pack_header.h

Source group: `group-020797-8bd5e805e23e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/asahi/genxml/agx_pack_header.h`

- **Purpose**
  - Shared support header for generated AGX pack/unpack code.
  - Provides low-level bit extraction/packing helpers, macro wrappers (`agx_pack`, `agx_unpack`, `agx_print`, `agx_merge`), and debug-time validation hooks.

- **Important symbols/configuration**
  - `__gen_unpack_uint`, `__gen_unpack_sint`, `__gen_unpack_float`, `__gen_unpack_half`.
  - LOD conversion helpers: `__gen_pack_lod` / `__gen_unpack_lod` with explicit clamp for 4:6 fixed-point safety.
  - Group encoding helpers: `__gen_to_groups` / `__gen_from_groups` for “0 means all” encodings.
  - Validation toggles:
    - Disabled in `NDEBUG` or `__OPENCL_VERSION__`.
    - Enabled debug path: `agx_genxml_validate_bounds`, `agx_genxml_validate_mask`, `agx_genxml_validate_exact`.

- **Dependencies**
  - Mesa/util/compiler headers: `compiler/libcl/libcl.h`, `util/bitpack_helpers.h`, `util/half_float.h`.
  - C runtime (`inttypes.h`, `stdio.h`) for debug printing outside OpenCL builds.

- **Integration role**
  - Included verbatim at top of generated `agx_pack.h` (from `gen_pack.py` + `meson.build` flow).
  - Defines runtime behavior and assertions used by all generated struct pack/unpack functions.

- **Risks**
  - Macro-heavy flow (`agx_pack`) is compact but non-obvious and easy to misuse.
  - Release/OpenCL builds compile out validation, so malformed fields may only surface as GPU behavior issues.
  - Group encoding semantics (`0` => all) can cause subtle off-by-one/limit mistakes if caller assumptions differ.

- **Study notes**
  - This file is hand-maintained infrastructure; everything after the sentinel comment is generated.
  - Understand this first before debugging generated packers: most invariants and diagnostics originate here.

---

## `sources/graphics/mesa/src/asahi/genxml/cmdbuf.xml`

- **Purpose**
  - Declarative AGX command stream schema: enums, packed struct layouts, bit ranges, and field modifiers.
  - Source of truth for auto-generated C packing/unpacking/printing code.

- **Important symbols/configuration**
  - Core reusable enums: formats/channels/layouts/filtering/wrap/depth-stencil/comparison/sample counts, etc.
  - High-value structs:
    - Resource descriptors: `Texture`, `PBE`, `Sampler`, `Border`, sparse metadata.
    - Pipeline/program state: `Counts`, PPP fragments/cull/varyings/output, USC descriptors.
    - Draw/dispatch command blocks: VDM (`PPP State`, `VDM State`, `Index List`, `Tessellate`, stream control), CDM (`Launch`, barriers, stream control).
    - ZLS and control registers: `ZLS Control`, `CR ISP ZLS Pixels`, `CR PPP Control`.
  - Modifier usage (`minus`, `shr`, `groups`, `log2`, exact tags) directly shapes generated arithmetic/validation behavior.
  - Numerous explicit “unknown” fields/comments document reverse-engineering status and uncertainty.

- **Dependencies**
  - Consumed by `gen_pack.py`; semantics depend on helper code in `agx_pack_header.h`.
  - No runtime code itself; purely generator input.

- **Integration role**
  - Central spec feeding `agx_pack.h`; driver-side command emission/parsing uses generated outputs.
  - Comments encode critical behavioral context (conditional fields by layout/mode, software-only fields, forbidden combinations).

- **Risks**
  - Reverse-engineered/unknown bits can regress silently if assumptions change across GPU generations.
  - Overloaded field regions (layout-dependent interpretations) are easy to misuse.
  - “Educated guess” areas (noted in comments) are fragile and need targeted validation.

- **Study notes**
  - Treat as hardware contract document plus RE notebook.
  - When tracing bugs, verify active mode/layout first, then map to the specific conditional field interpretation.

---

## `sources/graphics/mesa/src/asahi/genxml/gen_pack.py`

- **Purpose**
  - Code generator that parses `cmdbuf.xml` and emits C enums/structs plus pack/unpack/print functions.
  - Injects `agx_pack_header.h` content at generation start.

- **Important symbols/configuration**
  - Naming/sanitization helpers: `to_alphanum`, `safe_name`, `enum_name`, `prefixed_upper_name`.
  - Modifier pipeline:
    - Parsed by `parse_modifier` (`shr`, `minus`, `align`, `log2`, `groups`).
    - Applied in pack/unpack emission with inverse decode logic where applicable.
  - Core model classes:
    - `Field`, `Group` (field flattening, word contributors, mask checks), `Value`, `Parser`.
  - Generated safety behavior:
    - Bounds checks (`agx_genxml_validate_bounds`) for non-exact packed uint-like fields.
    - Unused-bit mask validation on unpack.
    - Exact-value validation for tagged fields.
  - `global_prefix = "agx"` controls generated symbol namespaces.

- **Dependencies**
  - Python stdlib (`xml.parsers.expat`, `math`, etc.).
  - Runtime dependency on helpers/macros from injected pack header.
  - Build invocation expects two args: XML input + header template content source.

- **Integration role**
  - Bridge from XML spec to compilable Mesa driver ABI helpers (`agx_pack.h`).
  - Determines generated ABI details (type widths, defaults, validation emission, formatting).

- **Risks**
  - Generator logic bugs propagate broadly to all command structs.
  - Some modifier handling is asymmetric/limited (`align` assert-only on unpack, transform style differs by type/path).
  - Uses direct `assert`/script crashes for invalid schema; poor diagnostics in CI unless logs are inspected.
  - Contains a dead stub `enum_prefix` (returns nothing), signaling minor maintainability debt.

- **Study notes**
  - For command encoding issues, inspect generated output and corresponding generator branch in `emit_pack_function`/`emit_unpack_function`.
  - Schema changes should be reviewed with generated diff + targeted runtime validation enabled (non-`NDEBUG`).

---

## `sources/graphics/mesa/src/asahi/genxml/meson.build`

- **Purpose**
  - Build-system wiring to generate `agx_pack.h` from `gen_pack.py`, `cmdbuf.xml`, and `agx_pack_header.h`.

- **Important symbols/configuration**
  - `custom_target('agx_pack')`:
    - `input`: generator script + XML + header template.
    - `output`: `agx_pack.h`.
    - `command`: `[prog_python, '@INPUT@']`.
    - `capture: true` (uses script stdout as file content).
  - `idep_agx_pack` dependency exports generated source, valgrind dep, include dir `"."`.

- **Dependencies**
  - Meson Python program (`prog_python`), `dep_valgrind`, local include dir.
  - Tight coupling to generator CLI argument order (`@INPUT@` sequence).

- **Integration role**
  - Ensures generated pack header participates in the build graph and is available to Asahi code using AGX command packing APIs.

- **Risks**
  - Argument-order coupling is implicit; changing `custom_target` input order can break generation semantics.
  - Generated-file debugging requires checking captured stdout pipeline, not direct script file writes.

- **Study notes**
  - If generation fails or output is malformed, inspect Meson target command expansion and generator stderr/asserts first.

