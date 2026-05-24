### `sources/graphics/mesa/src/panfrost/genxml/v4.xml`
- **Purpose:** Architecture-4 `panxml` schema defining GPU command-stream/data-descriptor layout (enums, packed structs, aggregates) for Panfrost codegen.
- **Important symbols/configuration:** Core enums (`Format`, `Draw Mode`, `Job Type`, `Texture Layout`, `MSAA`, `Func`, `Stencil Op`) and core structs (`Draw`, `Primitive`, `Renderer State`, `Texture`, `Sampler`, `Framebuffer Parameters`, `Job Header`, job payload/aggregate types).
- **Descriptor model highlights:** Fixed-layout framebuffer aggregate (`Framebuffer`, size 320) with local storage + tiler context + weights; draw/state descriptor pointers are 64-bit addresses with many `modifier` rules (`shr`, `minus`, `log2`).
- **Dependencies:** Relies on Mesa panfrost genxml parser/generator conventions (`type` references, packed bitfields, `aggregate`/`section` offsets, implicit unions via overlapping fields).
- **Integration role:** Source-of-truth spec for generated packing/unpacking helpers used when emitting jobs and state descriptors for arch 4.
- **Risks:** Heavy bit-overlap/union patterns (`Blend Shader` vs `Blend Equation`, `FBD` vs `Thread Storage`, clear/load field overlays) can cause silent corruption if wrong variant is selected; many non-linear encodings (`minus(1)`, shifted addresses).
- **Study notes:** Track fields by offset first, then semantic name; for debugging, validate defaults and modifiers before suspecting driver logic.

### `sources/graphics/mesa/src/panfrost/genxml/v5.xml`
- **Purpose:** Arch-5 schema evolution of the same command/state model.
- **Important symbols/configuration:** Adds/extends `Blend` struct, richer framebuffer/render-target model (`Render Target`, `RGB/YUV/AFBC` target structs, `ZS CRC Extension`, `Framebuffer pointer`), and expanded enums (`ASTC` formats, richer `Color Format`, `S Format`, `Sample Pattern`).
- **Key changes vs v4:** Fragment payload gains tile-enable map fields; framebuffer is decomposed into parameter block + external RT/ZS extension structures rather than the older monolithic v4 layout.
- **Dependencies:** Same genxml tooling, but with more explicit variant unions (single struct containing mutually exclusive format families).
- **Integration role:** Defines arch-5 packing for tile render targets, Z/S handling, CRC paths, and blend-state programming.
- **Risks:** Variant ambiguity (RGB vs YUV vs AFBC RT, ZS vs AFBC ZS vs S extension) and pointer metadata coupling (`Framebuffer pointer` flags/count must match actual attached blocks).
- **Study notes:** When tracing render output issues, verify `Render target count`, preload/unload bits, and matching block/MSAA/format triplets across parameter + target structs.

### `sources/graphics/mesa/src/panfrost/genxml/v6.xml`
- **Purpose:** Arch-6 descriptor schema with larger structural shifts in draw/render/tiler programming.
- **Important symbols/configuration:** New/expanded enums (`Pixel Kill`, `LOD Algorithm`, wider `AFBC Surface Flag`, `Write Value Type` immediates), new blend internals (`Internal Blend`, `Blend Shader`, `Blend Fixed-Function`), new preload controls (`Compute/Vertex/Fragment Preload`), and explicit tiler objects (`Tiler Heap`, `Tiler State`, `Tiler Context`).
- **Key changes vs v5:** `Draw` grows to size 32; tiler jobs now carry a separate tiler pointer/padding and shifted draw placement; framebuffer params include pre/post frame shader modes and pointers; write-value jobs support immediate payload values.
- **Dependencies:** Same XML codegen path, but far more mode-dependent unions and architecture-specific packing assumptions.
- **Integration role:** Governs arch-6 job submission ABI for compute/tiler/indexed-vertex paths and advanced RT/AFBC/ZS behavior.
- **Risks:** High risk of cross-arch descriptor reuse bugs due to changed sizes/offsets and added flags (`Reverse Issue Order`, `Clean Tile Write Enable`, pre/post frame shader controls).
- **Study notes:** Treat arch-6 descriptors as non-backward-compatible with v5 at field-layout level; verify aggregate offsets before interpreting dumps.

### `sources/graphics/mesa/src/panfrost/genxml/v7.xml`
- **Purpose:** Arch-7 schema update on top of v6 with further format, message-preload, and control-surface expansion.
- **Important symbols/configuration:** Much larger `Format` space (including many YUV/depth/stencil/RTZ variants), `RGB Component Order`, `Message Preload` (`LD_VAR` / `VAR_TEX`), renderer register-allocation controls, expanded AFBC/block format semantics (`No Write`, `AFBC Tiled`, extra AFBC flags).
- **Key changes vs v6:** Renderer state gains message preload slots and shader register allocation/wait dependency bits; CRC/ZS target encodings adjusted; broader color/YUV/depth format expressiveness.
- **Dependencies:** Same generator pipeline, with increased reliance on sparse enum correctness and variant selection logic.
- **Integration role:** Defines arch-7 ABI for shader invocation preloads, advanced format handling, and render-target/ZS programming.
- **Risks:** Sparse/reserved enum space and overlapping union fields increase chance of invalid encoded states; message preload misconfiguration can break shader input assumptions without obvious faults.
- **Study notes:** For arch-7 bring-up/debug, prioritize validating enum values written to descriptor dumps (especially format/block/swizzle/message-preload fields) against this XML before investigating compiler output.
