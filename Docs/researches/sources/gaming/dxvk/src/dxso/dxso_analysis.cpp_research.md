# Research: sources/gaming/dxvk/src/dxso/dxso_analysis.cpp

Source group: `group-017810-a5485174c32b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_analysis.cpp`
- **Purpose:** Lightweight pre-pass over decoded DXSO instructions to collect compile-time hints.
- **Important symbols/config:** `DxsoAnalyzer::processInstruction`, `m_parentOpcode`, `DxsoAnalysisInfo::{usesDerivatives, usesKill, coissues}`.
- **Dependencies:** `DxsoInstructionContext`/`DxsoOpcode` from decoder-side types.
- **Integration role:** `DxsoModule::analyze()` runs this before compilation; compiler later consumes `analysis.coissues` and flags.
- **Risks:** Derivative detection list is opcode-enumerated; comments show `TexLdd`/`TexLdl` intentionally excluded, so future opcode additions can be missed.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_analysis.h`
- **Purpose:** Declares analysis result payload and analyzer interface.
- **Important symbols/config:** `DxsoAnalysisInfo`, `DxsoAnalyzer::processInstruction/finalize`, `m_parentOpcode`.
- **Dependencies:** `dxso_modinfo.h`, `dxso_decoder.h`.
- **Integration role:** Shared contract between analyze pass and compiler/module.
- **Risks:** `bytecodeByteLength` is written in `finalize`; consumers must not assume initialized before run completion.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_code.cpp`
- **Purpose:** Implements raw token-stream iterator helpers.
- **Important symbols/config:** `DxsoCode` stores base pointer from `DxsoReader::currentPtr()`, `DxsoCodeIter::{read, at, ptrAt, skip}`.
- **Dependencies:** `DxsoReader`.
- **Integration role:** Decoder consumes `DxsoCodeIter` for sequential instruction decode.
- **Risks:** No bounds checks; correctness depends on caller’s decode length logic.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_code.h`
- **Purpose:** Declares code-token container and cursor abstraction.
- **Important symbols/config:** `DxsoCodeIter` pointer wrapper, `DxsoCode::iter()`.
- **Dependencies:** `dxso_reader.h`, base includes.
- **Integration role:** Thin bridge from byte reader to decoder/analyzer/compiler loops.
- **Risks:** Iterator arithmetic is unchecked and assumes valid DXSO blob.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_common.cpp`
- **Purpose:** Maps DXSO shader type to Vulkan/SPIR-V stage metadata.
- **Important symbols/config:** `DxsoProgramInfo::shaderStage()`, `executionModel()`.
- **Dependencies:** Vulkan enums and SPIR-V enums.
- **Integration role:** Compiler/final shader creation uses this to configure entry point/stage.
- **Risks:** Throws on unsupported program types; only VS/PS currently handled.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_common.h`
- **Purpose:** Common shader program metadata class and D3D9 type aliasing.
- **Important symbols/config:** `DxsoProgramType` alias, `DxsoProgramInfo` fields (`type`, `majorVersion`, `minorVersion`).
- **Dependencies:** D3D9 shader type definitions, DXSO include stack.
- **Integration role:** Central typed metadata passed across header/decoder/module/compiler.
- **Risks:** `m_type` has no explicit default initialization in default constructor path.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_compiler.cpp`
- **Purpose:** Core DXSO->SPIR-V translator for D3D9 vertex/pixel shaders.
- **Important symbols/config:**  
  - Instruction dispatch: `processInstruction` + large opcode switch.  
  - Resource setup: `emitDclConstantBuffer`, `emitDclSwvpConstantBuffer`, `emitDclSampler`, `setupRenderStateInfo`.  
  - Register/value pipeline: `emitGetOperandPtr`, `emitRegisterLoad`, swizzle/modifier helpers, ALU ops (`emitMul`, `emitDot`, etc.).  
  - Control flow lowering: loop/rep/if/else blocks with SPIR-V labels/merge ops.  
  - Texture pipeline: legacy SM1.x and SM2+ sampling modes, projection/bias/LOD/grad/depth/fetch4 handling.  
  - Finalization: `emitVsFinalize` / `emitPsFinalize`, fog/alpha test/depth clamp integration.
- **Dependencies:** Heavy coupling to `spirv_module`, D3D9 caps/spec constants/fixed-function helpers, binding/util helpers, analysis pass.
- **Integration role:** Main backend engine used by `DxsoModule::compile`; outputs `DxvkSpirvShader` plus metadata/signatures/constants used by runtime.
- **Risks:**  
  - Large stateful function body makes behavioral regressions easy (especially SM-version branches).  
  - Many bitmask/index assumptions (sampler slots, linker slots, constant ranges).  
  - Error paths throw in malformed control flow cases; decode/compiler must stay in lockstep.  
  - Coissue handling depends on analyzer ordering assumptions.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_compiler.h`
- **Purpose:** Declares compiler state model, helper structs, and full emit API surface.
- **Important symbols/config:** `DxsoScalarType/VectorType/ArrayType`, register/sampler structs, `DxsoCfgBlock` unions, `DxsoCompiler` members (bindings, signature masks, constant caches, sampler state).
- **Dependencies:** Decoder/register types, module/header/options, SPIR-V module, D3D9 constant/spec headers.
- **Integration role:** Defines persistent compile-time state and private lowering contracts used by `dxso_compiler.cpp`.
- **Risks:** High complexity and large mutable state footprint; subtle invariants (e.g., `m_insideFunction`, masks, explicit input/output bits) are easy to violate during changes.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_ctab.cpp`
- **Purpose:** Parses CTAB comment metadata header payload.
- **Important symbols/config:** `DxsoCtab` constructor reads seven u32 fields after validating `m_size == sizeof(DxsoCtab)`.
- **Dependencies:** `DxsoReader`.
- **Integration role:** Container for shader metadata parsing (currently mostly storage).
- **Risks:** Size check uses C++ object size; layout changes could break strict equality expectations.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_ctab.h`
- **Purpose:** Declares CTAB metadata object.
- **Important symbols/config:** private fields for creator/version/constants offsets/flags/target.
- **Dependencies:** `dxso_common.h`, `dxso_reader.h`.
- **Integration role:** Type holder for decoded CTAB section.
- **Risks:** No public accessors yet; parsed data may be underutilized or dead-path depending on callers.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_decoder.cpp`
- **Purpose:** Converts token stream into structured `DxsoInstructionContext`.
- **Important symbols/config:**  
  - Length decoding with SM-specific behavior: `decodeInstructionLength`.  
  - Operand decoding: destination/source/predicate + relative addressing token rules.  
  - Special instruction decoding paths: `Dcl`, `Def*`, `Comment`, control-flow ops.  
- **Dependencies:** Opcode-length table, enums, code iterator.
- **Integration role:** Shared frontend for analyzer and compiler loops (`DxsoModule::runAnalyzer/runCompiler`).
- **Risks:** Bitfield parsing is highly format-sensitive; wrong token-length logic cascades into full-stream misdecode.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_decoder.h`
- **Purpose:** Declares decoded IR-like instruction structures and decode context.
- **Important symbols/config:**  
  - Limits/constants: `DxsoMax*`.  
  - Operand metadata classes: `DxsoRegMask`, `DxsoRegSwizzle`, modifiers/comparisons/texld mode.  
  - `DxsoInstructionContext` and `DxsoDecodeContext`.
- **Dependencies:** common/enums/code modules.
- **Integration role:** Canonical decoded representation consumed by analysis + compiler.
- **Risks:** Several helper tables (`popCount`, `firstSet`) are nibble-based; assumes 4-bit masks only.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_enums.cpp`
- **Purpose:** Human-readable stringification for `DxsoOpcode`.
- **Important symbols/config:** `operator<<(std::ostream&, DxsoOpcode)`.
- **Dependencies:** enum definitions.
- **Integration role:** Logging/debug support (warnings and diagnostics).
- **Risks:** Must be manually kept in sync with enum additions.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_enums.h`
- **Purpose:** Declares DXSO opcode/register/semantic/texture enums.
- **Important symbols/config:** `DxsoOpcode` numeric layout (including `Phase/Comment/End` sentinels), `DxsoRegisterType`, `DxsoUsage`, `DxsoTextureType`.
- **Dependencies:** base include.
- **Integration role:** Shared protocol constants for decode + compile paths.
- **Risks:** Aliased register enum values (`Addr`/`Texture`, `TexcoordOut`/`Output`) require stage-aware interpretation to avoid misuse.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_header.cpp`
- **Purpose:** Parses first DXSO token into shader type and version.
- **Important symbols/config:** header masks `0xffff0000` (PS) and `0xfffe0000` (VS); extracts major/minor.
- **Dependencies:** `DxsoReader`, `DxsoProgramInfo`.
- **Integration role:** Initializes module program metadata used everywhere else.
- **Risks:** Hard-fails on unexpected header masks.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_header.h`
- **Purpose:** Header metadata wrapper for parsed program info.
- **Important symbols/config:** `DxsoHeader::info()`.
- **Dependencies:** common + reader headers.
- **Integration role:** `DxsoModule` owns one and passes info to decoder/compiler.
- **Risks:** Minimal; relies on parser correctness in `.cpp`.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_include.h`
- **Purpose:** Central include aggregator for DXSO subsystem.
- **Important symbols/config:** pulls DXVK shader types, COM utilities, logging, RC, misc utilities.
- **Dependencies:** multiple DXVK utility modules.
- **Integration role:** Reduces repeated include boilerplate across DXSO files.
- **Risks:** Broad include fan-in can increase compile coupling.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_isgn.h`
- **Purpose:** Signature and metadata structs for shader IO/constants usage tracking.
- **Important symbols/config:** `DxsoIsgnEntry`, `DxsoIsgn`, `DxsoDefinedConstant`, `DxsoShaderMetaInfo`.
- **Dependencies:** decoder types (`DxsoSemantic`, masks).
- **Integration role:** Compiler records interface semantics and constant usage; module exposes metadata upward.
- **Risks:** Fixed-size signature array (`2 * DxsoMaxInterfaceRegs`) assumes bounded declarations.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_modinfo.h`
- **Purpose:** Wrapper for module compilation options.
- **Important symbols/config:** `DxsoModuleInfo { DxsoOptions options; }`.
- **Dependencies:** `dxso_options.h`.
- **Integration role:** Caller-provided knobs for compiler behavior.
- **Risks:** Simple pass-through; behavior impact lives in compiler branches.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_module.cpp`
- **Purpose:** High-level DXSO module orchestration (analyze + compile).
- **Important symbols/config:** `DxsoModule::analyze`, `compile`, `runAnalyzer`, `runCompiler`; metadata capture (`m_isgn`, constants, sampler/RT masks).
- **Dependencies:** header/code/decoder/analyzer/compiler objects.
- **Integration role:** Entry point used by higher layers to turn bytecode into `DxvkShader`.
- **Risks:** Analyzer byte-length adjustment (`tokenCount += 1`) is subtle and easy to break if code iteration semantics change.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_module.h`
- **Purpose:** Public DXSO module API and stored compile artifacts.
- **Important symbols/config:** `compile(...)`, `analyze()`, metadata getters.
- **Dependencies:** reader/header/ctab/isgn/analysis + D3D9 layout.
- **Integration role:** Main object bridging raw bytecode and compiled shader + side metadata.
- **Risks:** Mutable internal metadata gets overwritten per compile call; thread-safety not implied.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_options.h`
- **Purpose:** Defines runtime-configurable DXSO compile behavior flags.
- **Important symbols/config:** `d3d9FloatEmulation`, `forceSamplerTypeSpecConstants`, `forceSampleRateShading`, `vertexFloatConstantBufferAsSSBO`, `sincosEmulation`.
- **Dependencies:** DXVK device + D3D9 options types.
- **Integration role:** Read by compiler at many decision points (math semantics, resource typing, sampling path).
- **Risks:** Options combinations can alter shader semantics and descriptor layouts.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_reader.cpp`
- **Purpose:** Implements raw byte-reader operations.
- **Important symbols/config:** `readTag`, `read`, `skip`, `store`.
- **Dependencies:** `<cstring>` for `memcpy`.
- **Integration role:** Underpins header/code/ctab parsing.
- **Risks:** No bounds validation; assumes caller guarantees buffer size.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_reader.h`
- **Purpose:** Declares bytecode reader and 4-char tag type.
- **Important symbols/config:** `DxsoTag`, `DxsoReader::{readu32, readf32, currentPtr}`.
- **Dependencies:** dxso include stack, cstdint.
- **Integration role:** Base input abstraction for all DXSO parsers.
- **Risks:** Private ctor pattern suggests sliced-state safety, but external reads can still overrun without upstream checks.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_tables.cpp`
- **Purpose:** Provides default opcode token lengths for legacy shader models.
- **Important symbols/config:** `DxsoGetDefaultOpcodeLength` large switch.
- **Dependencies:** enums + logging.
- **Integration role:** Decoder fallback when instruction length is not encoded in token (SM1.x behavior).
- **Risks:** Missing opcode entry returns `InvalidOpcodeLength` and logs warning; decode behavior then depends on caller handling.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_tables.h`
- **Purpose:** Declares opcode-length helper and invalid sentinel.
- **Important symbols/config:** `InvalidOpcodeLength`, `DxsoGetDefaultOpcodeLength`.
- **Dependencies:** enum header.
- **Integration role:** Shared decoder utility contract.
- **Risks:** None beyond sync with opcode enum.

### FILE: `sources/gaming/dxvk/src/dxso/dxso_util.cpp`
- **Purpose:** Implements semantic linker-slot allocator for VS/PS interface matching.
- **Important symbols/config:** global `g_linkerSlots`, `g_linkerSlotCount`, `RegisterLinkerSlot` with mutex.
- **Dependencies:** DXVK mutex, semantic types.
- **Integration role:** Compiler uses stable semantic->location mapping across shaders/fixed-function expectations.
- **Risks:** Global mutable state persists process-wide; mapping order depends on first-seen semantics (though mutex-protected).

### FILE: `sources/gaming/dxvk/src/dxso/dxso_util.h`
- **Purpose:** Binding-slot math and utility declarations for DXSO resources.
- **Important symbols/config:** `DxsoBindingType`, `DxsoConstantBuffers`, `computeResourceSlotId`, spec/SWVP slot helpers.
- **Dependencies:** common/decoder + D3D9 caps.
- **Integration role:** Centralized binding index convention used by compiler/resource metadata.
- **Risks:** Slot arithmetic is tightly coupled to descriptor layout assumptions across VS/PS.

### FILE: `sources/gaming/dxvk/src/dxso/meson.build`
- **Purpose:** Build manifest for `dxso` static library.
- **Important symbols/config:** `dxso_src` file list, `static_library('dxso', ...)`, `dxso_dep`.
- **Dependencies:** `dxbc_spirv_dep`, shared include path.
- **Integration role:** Wires all DXSO translation units into build graph and exports dependency handle.
- **Risks:** Source list is manual; forgetting new files silently omits functionality from build.

