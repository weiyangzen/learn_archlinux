# Research: sources/gaming/dxvk/src/dxvk/dxvk_shader_builtin.cpp

Source group: `group-017817-6471dec6088c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_sampler.h`
- **Purpose:** Defines sampler identity (`DxvkSamplerKey`), sampler lifetime object (`DxvkSampler`), global sampler descriptor heap (`DxvkSamplerDescriptorHeap`), and deduplicating sampler pool (`DxvkSamplerPool`).
- **Important symbols/config:** `DxvkSamplerKey` packs Vulkan sampler state into 4 dwords plus optional border color; `static_assert(sizeof(DxvkSamplerKey) == 32)` guards ABI/layout assumptions. `MaxSamplerCount = 2048` matches Vulkan lower-bound assumptions.
- **Dependencies:** Vulkan sampler types, descriptor abstractions (`dxvk_descriptor*`), hashing helpers (`DxvkHashState`), thread primitives (`dxvk::mutex`), and buffer/device classes.
- **Integration role:** Key is used as hash/equality key in `m_samplerLut`; pool owns fixed-capacity sampler slots, LRU metadata, and descriptor heap allocation/free flow. Heap object bridges legacy descriptor sets and descriptor-buffer style heap data.
- **Risks:** Heavy bitfield packing depends on compiler/ABI behavior and fixed-point encoding (`setLodRange`) precision. Border-color equality/hashing only when `hasBorder` is set must remain consistent with creation logic. Concurrency correctness depends on atomic refcount + pool locking discipline.
- **Study notes:** Follow implementations of `release`, LRU ops, and border-color registration (`registerBorderColor`/`allocBorderColor`) in corresponding `.cpp` for eviction and descriptor recycling behavior.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader.cpp`
- **Purpose:** Implements shader linkage hashing/equality, shader-stage create-info assembly, and shader pipeline library compile/lifetime logic (graphics pre-raster/fragment libraries and compute pipelines).
- **Important symbols/config:** `DxvkShaderLinkage::{eq,hash}` drives pipeline compatibility keys; `DxvkShader::s_cookie` assigns per-shader unique IDs; `DxvkShaderPipelineLibrary::compileShaderPipelineLocked` governs first-compile stats, cache-control path, and fallback compile path.
- **Dependencies:** Device feature queries (`canUseDescriptorHeap`, dynamic-state features, pipeline cache control features), pipeline layout/pipeline manager, shader metadata flags, and Vulkan pipeline creation APIs.
- **Integration role:** This is the runtime bridge from DXVK shader objects to actual Vulkan pipeline library handles; it chooses module identifier path vs SPIR-V path and emits highly dynamic partial pipelines for later linking.
- **Risks:** Feature gating is complex and branchy; wrong feature assumptions can produce invalid dynamic state usage. `FAIL_ON_PIPELINE_COMPILE_REQUIRED` path relies on identifier availability. Null-fragment special case uses `dxvk_dummy_frag`, so linkage must tolerate synthetic shader code.
- **Study notes:** Trace `canCreatePipelineLibrary()` + `canCreatePipelineLibraryForShader()` to understand when GPL is skipped; inspect call sites of `acquirePipelineHandle/releasePipelineHandle` for lifetime tracking behavior on 32-bit and tracked modes.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader.h`
- **Purpose:** Declares core shader abstractions and metadata contracts used across compile, linkage, and pipeline-library systems.
- **Important symbols/config:** `DxvkShaderCompileFlag` and `DxvkShaderSpirvFlag` encode device/workaround policy; `DxvkShaderMetadata` carries stage I/O/topology/specialization traits; `DxvkShaderPipelineLibrary` API exposes identifier retrieval and pipeline-handle management.
- **Dependencies:** Pipeline layout/binding map types, SPIR-V buffer/compression/module utilities, shader I/O metadata class, Vulkan shader/pipeline structs.
- **Integration role:** Header defines stable interfaces implemented by IR-backed shaders and consumed by pipeline manager/library code. `DxvkShaderStageInfo` packs maintenance5-style stage data (module code or module identifier) for pipeline creation.
- **Risks:** Some behavior is policy-sensitive (`m_needsCompile`, semantic I/O, spec-constant mask rules); misuse of stage ordering assumptions in `DxvkShaderPipelineLibraryKey::addShader` can break compatibility checks.
- **Study notes:** Keep enum flags and metadata fields synchronized with serializer/cache code (`dxvk_shader_cache.*`) and lowering logic (`dxvk_shader_ir.cpp`), since they are persisted and compared.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_builtin.cpp`
- **Purpose:** Implements IR-time construction helpers for built-in shaders (fullscreen VS, helper PS/CS, resource declarations) and conversion pipeline to SPIR-V.
- **Important symbols/config:** `DxvkBuiltInShader::buildShader` runs scalarize/CSE/remove-unused passes, then `spirv::SpirvBuilder`; helper methods (`declare*`, `export*`, `emit*`) encapsulate repetitive IR patterns; `buildLinearToSrgbFn` emits reusable conversion function.
- **Dependencies:** `dxbc_spv` IR builder/opcodes, IR passes, SPIR-V builder, format lookup utilities, shader dump path from `DxvkShader`.
- **Integration role:** Generates internal utility shaders in DXVK’s own IR dialect with predictable binding mapping (`DxvkBuiltInResourceMapping`) and optional debug dumping.
- **Risks:** Many helpers assume entry point exists (`dxbc_spv_assert`). Vector split/concat/store helpers are correctness-critical for component-wise operations. Format/aspect-based sampled type mapping must match runtime format interpretation.
- **Study notes:** Review where these helpers are invoked (not shown here) to map each built-in shader to concrete renderer tasks and verify push-data offset conventions.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_builtin.h`
- **Purpose:** Declares built-in shader helper API and small context structs returned for VS/PS/CS templates.
- **Important symbols/config:** `DxvkBuiltInResourceMapping` chooses descriptor-set index based on sampler-heap usage; `DxvkBuiltInShader` public helpers cover declaration, I/O export, control-flow helpers, vector utilities, and SPIR-V build.
- **Dependencies:** `dxbc_spv` IR/SPIR-V headers, `dxvk_device.h`, `dxvk_util.h`.
- **Integration role:** Provides reusable infrastructure for all generated built-in shaders, so built-ins share consistent binding and optimization behavior.
- **Risks:** API is broad; misuse of helper order (e.g., declaring resources before entrypoint) can create invalid IR. Some comments imply assumptions (single sampler usage in helpers) that callers must respect.
- **Study notes:** Use this header as a map of available IR-generation primitives; implementation details in `.cpp` clarify expected builder state invariants.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_cache.cpp`
- **Purpose:** Implements on-disk shader IR cache with LUT + binary blob files, lazy initialization, lookup, and async writer thread.
- **Important symbols/config:** `Status` state machine (`Uninitialized` → `OpenReadWrite`/`CacheDisabled`), LUT header magic/version check against `DXVK_VERSION`, checksum validation (`fnv1a`), async flush in `runWriter`.
- **Dependencies:** environment/file utilities, version header, shader IR object serialization APIs, mutex/condition/thread primitives.
- **Integration role:** Reduces repeated IR conversion cost by rehydrating `DxvkIrShader` from serialized IR + metadata + layout; writes newly seen shaders in background to minimize front-thread stalls.
- **Risks:** `freeInstance()` logic appears counterintuitive and should be reviewed carefully for lifetime safety. Cache format is append-only and version-tied; corruption fallback truncates cache. `writeString` uses `uint16_t` length, so very long names/strings are implicitly capped.
- **Study notes:** Verify lock ordering (`m_writeMutex` vs `m_fileMutex`) and behavior when cache parse fails (fallback to truncate/recreate). Check error paths that downgrade cache status.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_cache.h`
- **Purpose:** Declares singleton-style shader cache API and binary serialization helpers for LUT/metadata/layout payloads.
- **Important symbols/config:** `LutKey` = shader name + `DxvkIrShaderCreateInfo`; `LutEntry` stores offsets/sizes/checksum; helper templates `read/write` require trivially copyable types.
- **Dependencies:** thread/env/file utility modules; `dxvk_shader_ir.h` for shader payload types.
- **Integration role:** Contract layer between runtime shader compilation and persistent storage. Exposes minimal API: `lookupShader`, `addShader`, `getInstance`, `getDefaultFilePaths`.
- **Risks:** Serialization format is manual and tightly coupled to struct layouts and field order. Any metadata/layout schema changes must be reflected symmetrically in read/write paths and versioning.
- **Study notes:** Good file to audit if cache incompatibilities occur; all wire-format primitives are centralized here or in companion `.cpp`.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_io.cpp`
- **Purpose:** Implements shader I/O metadata ordering, location-mask computation, and cross-stage compatibility checks.
- **Important symbols/config:** `add` maintains sorted variable order for linear compatibility scan; `checkStageCompatibility` supports optional semantic matching and built-in generation exceptions.
- **Dependencies:** shader I/O struct definitions, SPIR-V built-in enum, string compare helpers, bitmask utilities.
- **Integration role:** Used by pipeline-library feasibility checks and runtime I/O fix-up decisions during SPIR-V emission.
- **Risks:** Compatibility logic is subtle (built-ins auto-generated in some stage transitions, component-count relaxation rules). Incorrect ordering assumptions would invalidate linear scan behavior.
- **Study notes:** Pair with `dxvk_shader_ir.cpp` I/O conversion to understand where semantic names/indexes originate and when semantic matching is enabled.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_io.h`
- **Purpose:** Defines shader I/O variable metadata (`DxvkShaderIoVar`) and container (`DxvkShaderIo`) with hashing/equality and compatibility helpers.
- **Important symbols/config:** Built-ins represented via `spv::BuiltIn` with `BuiltInMax` sentinel for user varyings; semantic fields included in hash/equality.
- **Dependencies:** Vulkan/SPIR-V enums, DXVK hash helpers.
- **Integration role:** Common metadata currency across IR lowering, shader cache serialization, linkage compatibility, and pipeline selection.
- **Risks:** `computeMask` uses 32-bit mask (locations beyond 31 are not representable). `getVar` returns by value, not reference, which may impact copy overhead but simplifies safety.
- **Study notes:** Ensure any added I/O attributes are included in `eq/hash` and serialization paths.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_ir.cpp`
- **Purpose:** Implements IR shader conversion pipeline, binding-model lowering, metadata/layout extraction, SPIR-V generation, and many shader-stage/resource mapping utilities.
- **Important symbols/config:** `DxvkIrLowerBindingModelPass` is the central pass: rewrites samplers to global heap + push-data indices, lowers UAV counters (prefer push-data+BDA when possible), collects `DxvkShaderMetadata`, builds `DxvkPipelineLayoutBuilder`. `DxvkIrShader::convertIr` provides one-time thread-safe conversion.
- **Dependencies:** `dxbc_spv` IR/serialization/passes/SPIR-V builder, DXVK pipeline layout and descriptor abstractions, shader compile options/flags, logger utilities.
- **Integration role:** Core bridge from source shader converter (`DxvkIrShaderConverter`) to executable SPIR-V and runtime binding layout used by descriptor management and pipeline creation.
- **Risks:** Extremely high complexity and feature-flag sensitivity. Push-data packing/alignment and resource-mask bookkeeping are error-prone. Access-op inference for UAV write merging is heuristic and can fall back to conservative behavior.
- **Study notes:** This is the key file for understanding DXVK’s modern shader pipeline. Study in passes: lifecycle (`convertIr`), lowering pass handlers, sampler/UAV-counter rewrites, then `getCode` linkage-time fixups.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_ir.h`
- **Purpose:** Declares IR shader create-info, abstract converter interface, and `DxvkIrShader` concrete shader implementation.
- **Important symbols/config:** `DxvkIrShaderCreateInfo` carries compile options plus flat-shading/streamout knobs and has deterministic `hash/eq`. `DxvkIrShaderConverter` abstracts front-end conversion and resource-index mapping. `DxvkIrShader` exposes metadata/layout/SPIR-V/serialized-IR getters.
- **Dependencies:** DXBC API, dxbc_spv IR headers, shader core header, threading primitives.
- **Integration role:** Type boundary between front-end shader translators and DXVK runtime compilation/cache/pipeline systems.
- **Risks:** API requires consistent behavior between `determineResourceIndex` and lowering pass assumptions; mismatch causes descriptor layout/runtime binding divergence.
- **Study notes:** Use this header to understand ownership model (`Rc`, deferred conversion, mutex+atomic state) before diving into `.cpp` internals.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_key.cpp`
- **Purpose:** Implements compact shader hash key construction, naming, equality, and hash-table hash.
- **Important symbols/config:** Constructors fold byte hashes and optional metadata hash into 4 dwords; `m_stage`, `m_xfb`, `m_size` are part of key identity; `toString` emits stage-prefixed stable hex name.
- **Dependencies:** `DxvkHashState`, Vulkan stage enums, small utility conversions (`toHex`, `getDword`).
- **Integration role:** Provides lookup identity likely used for shader dedup/tooling/file naming paths.
- **Risks:** Hash folding (`xor` into rotating 4-word array) is compact but collision-prone versus full hash storage; correctness relies on `eq` check after hash lookup.
- **Study notes:** `toString` output format (`vs|fs|...` + hex) is useful when correlating logs/cache artifacts.

## FILE: `sources/gaming/dxvk/src/dxvk/dxvk_shader_key.h`
- **Purpose:** Declares `DxvkShaderHash` key object for shader lookup and debug naming.
- **Important symbols/config:** Stores stage/XFB marker/code size and 128-bit folded hash payload (`std::array<uint32_t,4>`); exposes `stage`, `hasXfb`, `toString`, `eq`, `hash`.
- **Dependencies:** DXVK hash/include headers.
- **Integration role:** Shared lightweight identity object suitable for unordered_map keying via `DxvkHash/DxvkEq`.
- **Risks:** `m_stage` stored as `uint16_t`; assumes Vulkan stage bits used here fit expected range. Any change in hash input policy affects cache hit behavior across systems.
- **Study notes:** Pair with `.cpp` for exact serialization/display semantics when debugging cache misses or shader duplication.

