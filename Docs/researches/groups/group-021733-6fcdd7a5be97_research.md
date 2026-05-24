## FILE: `sources/graphics/mesa/src/panfrost/genxml/v13.xml`

- **Purpose:** Architecture-13 (`arch="13"`) hardware schema for Panfrost CSF-era command streams and descriptors. It defines bit-exact enums/structs used to pack GPU commands, resource descriptors, render state, and framebuffer/tiler metadata.
- **Important symbols/configuration:**  
  - Descriptor model: `Descriptor Type`, `Descriptor Header`, `Attribute`, `Buffer`, `Texture`, `Sampler`, `Plane*`, `Shader Program`, `Depth/stencil`.  
  - Command stream ISA: `CS Opcode` plus many `CS *` structs (`RUN_COMPUTE`, `RUN_FRAGMENT`, `RUN_IDVS2`, sync/arith/logic/branch/cache ops).  
  - Pipeline state blocks: `Draw`, `DCD Flags 0/1/2`, `Blend*`, `Primitive*`, `Local Storage`, `Tiler Context`, `Render Target*`, `ZS/S targets`.  
  - Framebuffer model: monolithic `Framebuffer Parameters` + `Framebuffer` aggregate + `Framebuffer pointer`.  
  - Compression/format space is large: `Format`, `Clump Format`, `AFBC*`, `AFRC*`, YUV conversion/swizzle/site enums.
- **Dependencies:** Depends on Panfrost genxml tooling and shared type vocabulary (`Pixel Format`, `Component Swizzle`, address modifiers like `shr`, `minus`, `log2`, etc.). These types are referenced here but not fully defined in this snippet.
- **Integration role:** Source-of-truth ABI for generated pack/unpack helpers and decoders used by Panfrost/PanVK command emission and debug decode paths targeting v13 GPUs.
- **Risks:**  
  - Bitfield/default drift can silently corrupt command buffers.  
  - Many reserved/internal enum values (`reserved`, “Internal only, do not use”) are easy footguns.  
  - Overlaid unions (`Render Target`, `ZS CRC Extension`, blend internals) require strict mode matching.  
  - Address/size modifiers (`shr`, `align`, split hi/lo fields) are error-prone in manual construction.
- **Study notes:** Start from execution flow (`REQ_RESOURCE` → `RUN_*` → `FINISH_*`/`WAIT`), then map descriptor families, then framebuffer/tiler state. Keep a reference table of defaulted fields because behavior depends heavily on implicit defaults.

## FILE: `sources/graphics/mesa/src/panfrost/genxml/v14.xml`

- **Purpose:** Architecture-14 schema, largely compatible in structure but with notable CS and fragment-interface evolution versus v13.
- **Important symbols/configuration (notable deltas):**  
  - CS ISA changes: `RUN_FRAGMENT2` replaces `RUN_FRAGMENT`; new `ENOP`; several v13 progress-oriented opcodes/fields are removed.  
  - Fragment interface redesign: `FRAGMENT SR` register map is substantially remapped (explicit flags/pointers/buffer slots; `FBD_POINTER` marked SW ABI at a different slot).  
  - Frame state is decomposed into `Fragment Flags 0/1/2/3`, `Fragment Bounding Box`, `Frame Size`, `VRS Image` instead of the older monolithic framebuffer-parameter shape.  
  - Format model updated: YUV/packed formats are renamed/restricted; AFBC/AFRC enums include new R10-packed style modes.  
  - Additional policy enums appear (for example `IRD Serialize Mode`, `Border Color Mode`, `Magnify Cutoff`).
- **Dependencies:** Same generator/runtime dependency class as v13; still relies on shared genxml type definitions and codegen backend.
- **Integration role:** Defines the v14 binary contract for command construction/decoding and is the migration target for newer Panfrost/PanVK paths.
- **Risks:**  
  - Porting v13 emit paths directly will break due to opcode/field/register-layout changes.  
  - Mixed-version helpers can mispack identical-looking structs whose semantics changed (especially fragment/job control fields).  
  - Enum tightening/reservation increases invalid-value risk if old constants are reused.
- **Study notes:** For v13→v14 migration, prioritize: `CS Opcode` table diff, `RUN_FRAGMENT`→`RUN_FRAGMENT2`, `FRAGMENT SR` remap, and new fragment flag blocks. Validate generated packers against known command streams before enabling runtime paths.
