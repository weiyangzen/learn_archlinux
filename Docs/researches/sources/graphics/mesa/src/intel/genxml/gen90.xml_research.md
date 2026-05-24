# Research: sources/graphics/mesa/src/intel/genxml/gen90.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/genxml/gen90.xml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/genxml/gen90.xml/chunk-34546f8a9972-00001-of-00002_research.md` |
| 2 | 262144-276051 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/genxml/gen90.xml/chunk-34546f8a9972-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-34546f8a9972-00001-of-00002`

## `sources/graphics/mesa/src/intel/genxml/gen90.xml` (chunk `0-262144`, partial)

### Purpose
Defines Skylake (Gen9) GPU packet/struct schema in Intel `genxml` format. This is declarative hardware interface data: command opcodes, packet lengths, bitfields, enums, and typed sub-structures for render, media/video, blitter, and MI command streams.

### Important Symbols / Configuration
- Top-level inheritance: `<import name="gen80.xml">` with selective `<exclude>` overrides, so Gen9 reuses Gen8 base definitions and replaces changed blocks.
- Core reusable enums/structs:
  - `Atomic_OPCODE`, `Attribute_Component_Format`
  - memory/control blocks like `MEMORYADDRESSATTRIBUTES`, `VDENC_SURFACE_CONTROL_BITS`
  - common state objects: `RENDER_SURFACE_STATE`, `SAMPLER_STATE`, `INTERFACE_DESCRIPTOR_DATA`, `COLOR_CALC_STATE`
- Major instruction families visible in this chunk:
  - Render 3DSTATE packets (`3DSTATE_*`, `PIPE_CONTROL`, `STATE_BASE_ADDRESS`, `PIPELINE_SELECT`)
  - MI commands (`MI_ATOMIC`, `MI_BATCH_BUFFER_START`, `MI_FLUSH_DW`, `MI_LOAD_REGISTER_IMM`, etc.)
  - Video/HCP/HUC/MFX/SFC/VDENC packets for HEVC/VP9/AVC/VP8/JPEG pipelines.
- Encoding conventions:
  - `length` and `bias` determine final DW count behavior.
  - strict bit typing (`bool`, fixed-point types, `address`, `offset`, `mbz`, nested struct types).
  - many `MOCS` fields marked `nonzero="true"`.

### Dependencies
- Strong dependency on imported `gen80.xml` for inherited and referenced types not redefined here.
- Depends on downstream Mesa genxml tooling that parses XML and generates pack/unpack helpers + validation metadata used by Intel driver code.

### Integration Role
Acts as the canonical Gen9 packet layout source for command emission. Driver components (render/media backends) rely on generated definitions to build correct command buffers and state blobs.

### Risks / Sharp Edges
- Bitfield aliasing/overlap is intentional in places (alternate interpretations by mode); easy to misuse without packet-context awareness.
- Reused numeric values with different semantic labels (e.g., tiled resource mode aliases) can confuse validation/tests.
- `length`/`bias` mismatches are high-impact (GPU hangs or invalid command parsing).
- Engine-specific opcode namespaces require correct pipeline selection; wrong engine context can silently corrupt command streams.
- Chunk ends mid-definition (`VDENC_PIPE_MODE_SELECT` field truncation), so this is not a complete file view.

### Study Notes
- Read as a schema, not executable logic: prioritize packet headers (`Command Type/Opcode/SubOpcode`) first, then payload fields.
- Group by subsystem for learning: 3DSTATE + MI (render path), HCP/HUC/MFX/VDENC/SFC (media path).
- Track nested struct reuse (`MEMORYADDRESSATTRIBUTES`, `HCP_*`, `VDENC_*`) to understand address/control programming patterns across commands.

### Chunk 2: `chunk-34546f8a9972-00002-of-00002`

### CHUNK Notes: `sources/graphics/mesa/src/intel/genxml/gen90.xml` (bytes 262144–276051)

**Purpose**
- This chunk defines Gen9 Intel GPU command/register metadata in XML for Mesa’s `genxml` pipeline.
- It covers:
  - Video encode/decode command packets (`VDENC_*`, `VD_PIPELINE_FLUSH`).
  - Low-level GT/cache/chicken/debug/status registers (`CACHE_MODE_*`, `GT_MODE`, `SC_INSTDONE`, etc.).
- The data is declarative: field names, bit ranges, types, defaults, and enum values.

**Important symbols / configuration**
- Video commands:
  - `VDENC_REF_SURFACE_STATE`, `VDENC_SRC_SURFACE_STATE`: include shared `VDENC_SURFACE_STATE_FIELDS` payload.
  - `VDENC_WALKER_STATE`: macroblock/LCU start coordinates, slice boundary fields, luma weight denominator.
  - `VDENC_WEIGHTSOFFSETS_STATE`: forward/backward reference weights and offsets (signed/int fields).
  - `VD_PIPELINE_FLUSH`: done/flush bits for HEVC, VD-ENC, MFX, and parser units.
- Register blocks:
  - `CACHE_MODE_0`, `CACHE_MODE_1`: cache/compression/optimization toggles plus explicit mask bits for controlled writes.
  - `CS_CHICKEN1`: preemption/replay mode configuration.
  - `CS_DEBUG_MODE2`, `COMMON_SLICE_CHICKEN2`, `SLICE_COMMON_ECO_CHICKEN1`: debug/workaround “chicken” knobs with masks.
  - `GT_MODE`: slice/subslice hashing modes and masks.
  - `RPSTAT0`: previous/current GT frequency telemetry.
  - `SC_INSTDONE`: per-subunit completion bits.

**Dependencies**
- Depends on genxml schema semantics (`instruction`, `register`, `field`, `value`, `type`, bit slicing).
- Depends on shared type definitions not shown in this chunk (notably `VDENC_SURFACE_STATE_FIELDS`).
- Consumed by Mesa Intel tooling/codegen that emits pack/unpack structs and command helpers from XML.

**Integration role**
- Acts as hardware contract data between Mesa driver code and Gen9 command streamer/register interface.
- Centralizes packet opcodes/subopcodes/default lengths and register bit layouts used by command emit paths and debug/status tooling.
- Masked register fields indicate read-modify-write style programming expectations in driver code.

**Risks / correctness traps**
- Bitfield mistakes are high impact: wrong `dword`/bit ranges can silently misprogram hardware.
- Similar command names (`REF` vs `SRC`) differ only by subopcode; easy to swap.
- Mask/value pairing in `CACHE_MODE_*` and chicken registers is error-prone if writers set value without corresponding mask.
- Mixed naming (`Media Command Opcode` vs `Media Command OpCode`) could cause tooling edge cases if parsers are strict.
- Signed `int` weight/offset fields require careful range handling when packing.

**Study notes**
- Cross-check this chunk with generated headers/C packers for Gen9 to confirm field naming and masks map 1:1.
- Trace where `VD_PIPELINE_FLUSH` done bits are polled/used in media synchronization.
- Compare `GT_MODE`/preemption fields against runtime policy code to understand when driver overrides defaults.
- Review definition site of `VDENC_SURFACE_STATE_FIELDS` to complete encode-surface interpretation.
