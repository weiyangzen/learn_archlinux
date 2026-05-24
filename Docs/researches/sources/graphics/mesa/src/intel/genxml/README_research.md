# Research: sources/graphics/mesa/src/intel/genxml/README

Source group: `group-021528-bcbc0470ef0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/genxml/README`

**Purpose**
- Design rationale for Intel `genxml` code generation: prefer explicit pack functions over C bitfields for GPU command/state encoding.
- Documents maintenance rules for deterministic XML ordering.

**Important symbols/configuration**
- Pack-function model: template structs -> validated/transformed DWORD packing.
- `gen_sort_tags.py`: canonical sorter for XML stability.
- Tag ordering contract: `<enum>`, `<struct>`, `<instruction>`, `<register>`.
- Field ordering contract: `<field>` sorted by `start` bit.
- Versioning note: files named `gen*` use `verx10`; XML `gen` attribute is hardware generation.

**Dependencies**
- Depends on generator pipeline that consumes XML and emits C headers/packers.
- Sorting flow depends on `src/intel/genxml/gen_sort_tags.py`.

**Integration role**
- Governs how all Intel genxml definitions are authored so generated headers are compiler-stable, reviewable, and relocation/validation-friendly.
- Serves as contributor contract for future XML edits.

**Risks**
- If contributors bypass sort/order rules, diffs become noisy and tooling that expects dependency order can break.
- Misunderstanding overlap/union handling can reintroduce bitfield-style truncation/ABI issues.
- Validation only helps when assertions are active in relevant builds.

**Study notes**
- Core tradeoff: predictable bitwise packing + runtime checks vs compiler-managed bitfields.
- Key operational value: packers centralize type conversion, relocation annotation, and overflow assertions.

---

## `sources/graphics/mesa/src/intel/genxml/gen110.xml`

**Purpose**
- Hardware spec schema for Intel Gen11 (`name="ICL"`, `gen="11"`), defining enums/structs/instructions/registers used to generate command pack/unpack code.

**Important symbols/configuration**
- `<import name="gen90.xml">` with targeted `<exclude .../>`: Gen11 inherits prior definitions while replacing/removing specific legacy items.
- Major schema blocks:
  - **Enums**: e.g., `Texture Coordinate Mode`.
  - **Structs**: reusable state payloads (`RENDER_SURFACE_STATE`, `SAMPLER_STATE`, AVS coefficient tables, codec helper structs).
  - **Instructions**: render/media/video/MI packets (e.g., `3DSTATE_*`, `PIPE_CONTROL`, `STATE_BASE_ADDRESS`, `HCP_*`, `MFX_*`, `VDENC_*`, `MI_*`).
  - **Registers**: MMIO definitions (`CACHE_MODE_*`, `INSTDONE_*`, `L3CNTLREG`, etc.).
- Key field metadata patterns:
  - `default=...` opcodes/lengths for canonical packet headers.
  - Typed bitfields (`bool`, `uint`, fixed-point like `u4.8`, `s1.6`, `address`, `offset`).
  - `nonzero="true"` constraints (notably MOCS-like fields).
  - Repeated payloads via `<group count=... size=...>`.

**Dependencies**
- Directly depends on `gen90.xml` baseline for inherited definitions.
- Depends on generator tooling that interprets this schema into C pack functions and validation.
- Indirectly depends on shared type/enum definitions referenced by name (e.g., `MEMORYADDRESSATTRIBUTES`, `3DSTATE_CONSTANT_BODY`, `VDENC_PICTURE`).

**Integration role**
- Central source of truth for Gen11 command encoding used by Mesa Intel driver paths across render, blitter, and media engines.
- Drives correctness of packet emission, relocation handling, and register programming for both graphics and video encode/decode stacks.

**Risks**
- High blast radius: a single bit-range/type/default mistake can misprogram hardware globally.
- Overlapping/aliased fields (same dword/bits with multiple semantic views) require strict caller discipline.
- Long variable-length constructs (`group count="0"`/implicit payloads) are easy to misuse if command length and payload sizing diverge.
- Import/exclude drift can create silent incompatibilities between inherited and Gen11-overridden definitions.
- Mixed engine coverage (`render|video|blitter`) increases chance of cross-engine misuse.

**Study notes**
- Read this file as a declarative ISA map, not business logic.
- Start from frequent packets first (`STATE_BASE_ADDRESS`, `PIPE_CONTROL`, `MI_*`, `3DSTATE_*`) to understand common packing idioms.
- Then study media families (`HCP_*`, `MFX_*`, `VDENC_*`, `SFC_*`) as separate subdomains with their own state lifecycles.
- Pay special attention to `length`, `bias`, `default` opcode fields and address/offset field widths; these are the main correctness anchors.

